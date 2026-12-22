#!/usr/bin/env python3
"""Offline numerical checks for simulate.py. Not biological replication."""
import contextlib
import io
import math
from pathlib import Path
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
sim = runpy.run_path(str(HERE / 'simulate.py'))
base, regimes = sim['P'], sim['REGIMES']
# Only numerical-test settings, not a second source of biological parameters.
TEST = {'tag': 'ASSUMPTION', 'steps_per_unit': 40, 'atol': 1e-10,
        'rtol': 1e-8, 'probe': 1e-7, 'near_equal': 1e-12, 'refinement': 2}


def rk4(a, b, f, mu, t):
    """Integrate independently without using the closed-form kernel."""
    steps = math.ceil(t * TEST['steps_per_unit'])
    h = t/steps
    s, r = 1-f, f
    def rhs(u, v):
        return a*u, b*v+mu*u
    for _ in range(steps):
        k1, l1 = rhs(s, r)
        k2, l2 = rhs(s+h*k1/2, r+h*l1/2)
        k3, l3 = rhs(s+h*k2/2, r+h*l2/2)
        k4, l4 = rhs(s+h*k3, r+h*l3)
        s += h*(k1+2*k2+2*k3+k4)/6
        r += h*(l1+2*l2+2*l3+l4)/6
    return s, r


def agreement(observed, reference):
    for u, v in zip(observed, reference):
        if not math.isclose(u, v, rel_tol=TEST['rtol'], abs_tol=TEST['atol']):
            raise AssertionError((u, v))


def trajectories():
    count = 0
    for p in regimes.values():
        for x, y in [(0., 0.), (p['pd'], 0.), (p['pd'], p['ct'])]:
            d = p['delivery']
            kp = d*x/(p['ec_p']+d*x)
            kc = d*y/(p['ec_c']+d*y)
            k = p['k_p']*kp + p['k_extra']*kp*kc
            a = p['g_s']-p['mu']-k
            b = p['g_r']-p['rho']*k
            for t in (p['time'], p['long_time'], p['domains']['time'][1]):
                s, r = rk4(a, b, p['f'], p['mu'], t)
                result = sim['outcome'](dict(p, pd=x, ct=y, time=t))
                agreement((result.total, result.resistant, result.share), (s+r, r, r/(s+r)))
                count += 1
    for gap in (-TEST['near_equal'], 0., TEST['near_equal']):
        a = -base['g_s']
        b = a + gap
        for mu in (0., base['mu']):
            t, f = base['time'], base['f']
            agreement(sim['state'](t, a, b, f, mu), rk4(a, b, f, mu, t))
            count += 1
    return count


def boundaries():
    count = 0
    for name, p in regimes.items():
        for key, domain in base['domains'].items():
            if name != 'baseline' and key != 'ct':
                continue
            first, original = sim['scan'](p, key, domain)
            old = base['segments']
            try:
                base['segments'] *= TEST['refinement']
                second, refined = sim['scan'](p, key, domain)
            finally:
                base['segments'] = old
            assert first == second
            for gate, changes in original.items():
                assert len(changes) == len(refined[gate]), (key, gate)
                for (a, b, bad), (left, right, bad2) in zip(changes, refined[gate]):
                    x = (a+b)/2
                    assert bad == bad2 and abs(x-(left+right)/2) <= base['tol']
                    def failed(v):
                        return sim['evaluate'](dict(p, **{key: v}))[3][gate]
                    assert failed(x-TEST['probe']) != bad and failed(x+TEST['probe']) == bad
                    count += 1
    return count


def cap_checks():
    """Invert the host response numerically and test both sides of b=0."""
    for p in regimes.values():
        cap, pressure, a, b, critical = sim['capped_modes'](p)
        def exceeds(y):
            host = (p['h_p']*p['pd']/(p['hc_p']+p['pd']) +
                    p['h_c']*y/(p['hc_c']+y))
            return host > p['limit']
        lo, hi = 0., 1.
        while not exceeds(hi):
            hi *= 2
        while hi-lo > TEST['atol']:
            mid = (lo+hi)/2
            if exceeds(mid):
                hi = mid
            else:
                lo = mid
        assert lo-TEST['atol'] <= cap <= hi+TEST['atol']
        x, y = p['pd']*p['delivery'], lo*p['delivery']
        k = x/(p['ec_p']+x)*(p['k_p'] + p['k_extra']*y/(p['ec_c']+y))
        agreement((pressure, a, b, critical),
                  (k, p['g_s']-p['mu']-k, p['g_r']-p['rho']*k, p['g_r']/k))
        assert (a < 0 and b < 0) == (k > max(p['g_s']-p['mu'], p['g_r']/p['rho']))
        for sign in (-1, 1):
            probe = dict(p, ct=cap, rho=critical + sign*TEST['probe'])
            assert sign*sim['rates'](probe)[1] < 0
    return len(regimes)


def repeat():
    # Render in a temporary directory; verification never overwrites saved outputs.
    buf = io.StringIO()
    with tempfile.TemporaryDirectory() as temp:
        entry = Path(temp) / 'simulate.py'
        entry.write_bytes((HERE / 'simulate.py').read_bytes())
        with contextlib.redirect_stdout(buf):
            runpy.run_path(str(entry), run_name='__main__')
        assert (entry.parent / 'results.md').read_bytes() == (HERE / 'results.md').read_bytes()
        assert buf.getvalue().encode('utf-8') == (HERE / 'stdout.txt').read_bytes()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to retain all checks.')
    print(f'PASS: {trajectories()} RK4 comparisons including equal and nearly equal rates')
    print(f'PASS: {boundaries()} gate transitions at two grid resolutions and two-sided probes')
    print(f'PASS: {cap_checks()} independent harm-boundary and critical susceptibility checks')
    repeat()
    print('PASS: deterministic stdout and Markdown match captured files byte for byte')
