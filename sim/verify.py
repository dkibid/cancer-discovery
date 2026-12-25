#!/usr/bin/env python3
"""Offline numerical checks for simulate.py. Not biological replication."""
from decimal import Decimal
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import runpy
import subprocess
import sys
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
    for u, v in zip(observed, reference, strict=True):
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


Opt, extended = sim['Options'], sim['extended']


def direct(p, opt):
    """Direct RK4 in physical coordinates; no divisor or simulator helpers.

    Integrate m as its own state, splitting steps at 12. Use the outgoing
    derivative only after finishing the last step of the preceding phase.
    """
    s, r, m = 1-p['f'], p['f'], 0.
    h = 1 / TEST['steps_per_unit']
    peak, lowest, when = 0., 1., 0.
    start = 0
    for end in (12, 60, 120, 180):
        x, y = p['pd'], p['ct']
        if start >= 12 and opt.schedule == 'induction_maintenance':
            x, y = .75*x, 0.
        dx, dy = x*p['delivery'], y*p['delivery']
        k = dx/(dx+p['ec_p'])*(p['k_p']+p['k_extra']*dy/(dy+p['ec_c']))
        peak = max(peak, p['h_p']*x/(x+p['hc_p']) + p['h_c']*y/(y+p['hc_c']))
        a, b = p['g_s']-k-p['mu'], p['g_r']-p['rho']*k
        speed = (dx+dy)/12 if opt.memory else 0.

        def rhs(u, v, z):
            crowd = p['g_s']*(u+v)/opt.capacity if opt.capacity is not None else 0.
            return ((a-crowd)*u, (b-opt.gain*z-crowd)*v+p['mu']*u, speed*(1-z))

        if start == 0:
            ds, dr, _ = rhs(s, r, m)
            falling = ds+dr < 0
        for i in range((end-start)*TEST['steps_per_unit']):
            k1, l1, m1 = rhs(s, r, m)
            k2, l2, m2 = rhs(s+h*k1/2, r+h*l1/2, m+h*m1/2)
            k3, l3, m3 = rhs(s+h*k2/2, r+h*l2/2, m+h*m2/2)
            k4, l4, m4 = rhs(s+h*k3, r+h*l3, m+h*m3)
            s += h*(k1+2*k2+2*k3+k4)/6
            r += h*(l1+2*l2+2*l3+l4)/6
            m += h*(m1+2*m2+2*m3+m4)/6
            if s+r < lowest:
                lowest, when = s+r, start+(i+1)*h
        rebound = (s+r)/lowest if falling and 0 < when < end else 1.
        yield end, s, r, m, peak, lowest, when, rebound
        start = end


def combined():
    grid = product(regimes.values(), [(0., 0.), (1., 0.), (1., 1.)],
                   ('v1', 'induction_maintenance'), (None, .5, 2., 10.), (0., .005, .015, .04))
    count = 0
    for p, (x, y), schedule, c, eta in grid:
        q = dict(p, pd=x, ct=y)
        opt = Opt(schedule, c, bool(eta), eta)
        for t, s, r, m, peak, sampled_min, when, rebound in direct(q, opt):
            params = dict(q, time=t)
            o = extended(params, opt)
            agreement((o.total, o.resistant, o.share, sim['memory'](q, opt, t), o.harm),
                      (s+r, r, r/(s+r), m, peak))
            # A sampled RK minimum bounds the continuous one from above, up
            # to integration noise. Refine the actual extremum separately.
            assert 0 < o.nadir <= sampled_min+TEST['atol']+TEST['rtol']*sampled_min
            # For this finite grid only: one RK sampling interval in time,
            # with a separate tolerance for discretization at smooth minima.
            assert abs(o.nadir_time-when) <= 1/TEST['steps_per_unit']+TEST['atol']
            assert math.isclose(o.nadir, sampled_min, rel_tol=1e-6, abs_tol=TEST['atol'])
            assert math.isclose(o.rebound, rebound, rel_tol=1e-6)
            fine = extended(params, opt, step=.25)
            agreement((o.total, o.resistant, o.nadir, o.rebound, o.slope),
                      (fine.total, fine.resistant, fine.nadir, fine.rebound, fine.slope))
            if o.rebound != 1.:
                assert 0 < o.nadir_time < t
                agreement((o.rebound*o.nadir,), (o.total,))
            count += 1
    return count


def extension_checks():
    assert Opt() == Opt('v1', None, False, .005)
    assert all(v['tag'] == 'ASSUMPTION' for v in sim['EXTENSIONS'].values())
    for p in regimes.values():
        assert extended(p) == extended(p, Opt(gain=.04)) == sim['outcome'](p)
        assert extended(p, Opt(memory=True, gain=0.)) == sim['outcome'](p)
    for invalid in (0., -1., math.nan, math.inf, -math.inf, False):
        try:
            Opt(capacity=invalid)
        except ValueError:
            continue
        raise AssertionError(('accepted invalid capacity', invalid))
    switch = 'induction_maintenance'
    for c, enabled in product((None, .5, 10.), (False, True)):
        op = Opt(switch, c, enabled)
        assert sim['inputs'](base, op, math.nextafter(12., 0.)) == (1., 1.)
        assert sim['inputs'](base, op, 12.) == sim['inputs'](base, op, 180.) == (.75, 0.)
        assert sim['inputs'](dict(base, ct=0.), op, 0.) == (1., 0.)
        left = extended(dict(base, time=12.), Opt('v1', c, enabled))
        mid = extended(dict(base, time=12.), op)
        for z in (left, extended(dict(base, time=12.-1e-9), op), extended(dict(base, time=12.+1e-9), op)):
            agreement((mid.total, mid.resistant), (z.total, z.resistant))
        assert left.slope < mid.slope and mid.harm == left.harm
        agreement((sim['exposure'](base, op, 60.),), (.7*(24+.75*48),))
    o = extended(dict(base, time=180.), Opt(switch))
    assert o.nadir_time == 12. and o.rebound > base['bounce']
    assert extended(regimes['worst'], Opt(switch)).harm > regimes['worst']['limit']
    for schedule, gain in product(('v1', switch), (.005, .015, .04)):
        op = Opt(schedule, None, True, gain)
        ts = (0., 1e-12, 1., 11.99, 12., 12.01, 60., 180., 1e8)
        values = [sim['memory'](base, op, t) for t in ts]
        assert values[0] == 0. and values[-1] == 1. and values == sorted(values)
        assert all(0 <= m <= 1 and 0 <= op.eta*m <= gain for m in values)
        for t in ts:
            assert sim['memory'](dict(base, delivery=0.), op, t) == 0.
            assert sim['memory'](base, Opt(schedule), t) == 0.
            b0 = sim['coefficients'](base, Opt(schedule), t)[1]
            b = sim['coefficients'](base, op, t)[1]
            agreement((b0-b,), (gain*sim['memory'](base, op, t),))
        agreement(sim['limiting_modes'](base, op), sim['coefficients'](base, op, ts[-1])[:2])
        for t in (12., 60., 180.):
            p = dict(base, time=t)
            ref = extended(p, op)
            prev = 0.
            for c in (math.ulp(0.), 1e-200, 1e-10, .5, 1., 2., 10., 1e15, sys.float_info.max):
                o = extended(p, Opt(schedule, c, True, gain))
                assert prev <= o.total and 0 < o.resistant < o.total and o.nadir > 0
                assert all(z.is_finite() if isinstance(z, Decimal) else math.isfinite(z)
                           for z in (o.total, o.resistant, o.nadir, o.slope))
                agreement((o.share,), (ref.share,))
                if c >= 1e15:
                    agreement((o.total, o.resistant, o.rebound), (ref.total, ref.resistant, ref.rebound))
                prev = o.total
    # Limiting behavior is a sign calculation, not extrapolation from t=180.
    for sched, eta in product(('v1', switch), (0., .005, .015, .04)):
        a, b = sim['limiting_modes'](base, Opt(sched, 2., bool(eta), eta))
        assert (a > 0) == (sched == switch)
        assert (b > 0) == (eta < (.015 if sched == 'v1' else .04))
    # At capacity, untreated pure S stays at N=1. One 180-unit quadrature
    # step used to report spurious growth even though positivity held.
    equilibrium = dict(base, pd=0., ct=0., f=0., mu=0., time=180.)
    unit = Opt(capacity=1.)
    for step in (.5, .25):
        o = extended(equilibrium, unit, step=step)
        agreement((o.total, o.nadir, o.slope), (1., 1., 0.))
    for invalid in (180., math.nextafter(.5, math.inf), 0., -1., math.nan, math.inf):
        try:
            extended(equilibrium, unit, step=invalid)
        except ValueError:
            continue
        raise AssertionError(('accepted invalid extension step', invalid))
    for f in (0., 1.):
        # Pure S or pure R, untreated, no conversion: logistic reference.
        q = dict(base, pd=0., ct=0., f=f, mu=0.)
        g = q['g_r'] if f else q['g_s']
        for c in (.5, 1., 10.):
            eq = g*c/q['g_s']
            agreement((extended(q, Opt(capacity=c)).total,), (eq/(1+(eq-1)*math.exp(-g*q['time'])),))


# Pinned to e550ca4, not derived from the new simulator or its mutable captures.
V1_STDOUT = '5e771102504adaa8f27d223eb8692bca843de53a07dfe6d81a3e8477a8663238'
V1_TABLES = 'd4f811964ea4c34debd99ab212dc1dfed577f959054b979498c13028c7ee93d0'
V1_PARAMS = '1ea6429bbfa99ceeee549d3931d906a8c8e5b62e03d12029691e65b0f5574ab2'


def repeat():
    frozen = (HERE / 'v1_stdout.txt').read_bytes()
    assert sha256(frozen).hexdigest() == V1_STDOUT, 'v1 fixture differs from committed original'
    assert sha256(json.dumps(base, sort_keys=True, separators=(',', ':')).encode()).hexdigest() == V1_PARAMS
    saved = (HERE / 'stdout.txt').read_bytes()
    md = (HERE / 'results.md').read_bytes()
    assert sha256(md[md.index(b'| Regime | Time |'):md.index(b'## Equations')]).hexdigest() == V1_TABLES
    with tempfile.TemporaryDirectory() as temp:
        entry = Path(temp) / 'simulate.py'
        entry.write_bytes((HERE / 'simulate.py').read_bytes())
        output = entry.with_name('results.md')

        def run(*args, valid=True):
            proc = subprocess.run([sys.executable, '-I', str(entry), *args], capture_output=True, cwd=temp)
            if valid:
                assert proc.returncode == 0 and not proc.stderr, proc.stderr
            else:
                assert proc.returncode == 2 and b'error:' in proc.stderr and not proc.stdout
            return proc.stdout

        for args in ([], ['--schedule', 'v1', '--capacity', 'None', '--memory', 'False']):
            assert run(*args) == frozen, 'default stdout differs from v1'
            assert output.read_bytes() == md
            output.unlink()
        full = run('--report')
        assert full == saved and full.startswith(frozen) and b'## Table C' in full
        assert output.read_bytes() == md
        output.unlink()
        for c in ('0', '-0', '-1', 'nan', 'inf', '-inf', '1e999', 'invalid'):
            run('--capacity='+c, valid=False)
        for args in (['--schedule', 'typo'], ['--memory', 'yes'], ['--gain', '.005'],
                     ['--memory', 'True', '--gain', 'nan'], ['--report', '--capacity', '2']):
            run(*args, valid=False)
        row = run('--schedule', 'induction_maintenance', '--capacity', '2', '--memory', 'True')
        assert b'induction_maintenance C=2.0 memory=True eta=0.005' in row
        assert b'| induction_maintenance | 180 |' in row and not output.exists()
        for script in (entry, Path(__file__)):
            proc = subprocess.run([sys.executable, '-I', '-O', str(script)], capture_output=True, cwd=temp)
            assert proc.returncode != 0 and b'without -O' in proc.stderr and not proc.stdout


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to retain all checks.')
    print(f'PASS: {trajectories()} RK4 comparisons including equal and nearly equal rates')
    print(f'PASS: {boundaries()} gate transitions at two grid resolutions and two-sided probes')
    print(f'PASS: {cap_checks()} independent harm-boundary and critical susceptibility checks')
    extension_checks()
    print('PASS: switch continuity, peak harm, step bounds, logistic equilibrium, capacity limits, bounded memory and limiting signs')
    print(f'PASS: {combined()} direct RK4 and refinement comparisons across 288 configurations')
    repeat()
    print('PASS: frozen v1 parameters, tables and CLI bytes; report, invalid options and -O guards')
