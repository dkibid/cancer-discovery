#!/usr/bin/env python3
"""E1 only: deterministic, unitless stress test; no patient dosing or fitting.

Run from the project root: python3 sim/simulate.py
Python standard library only. No network, patient records, or external files.
"""
import argparse
from dataclasses import dataclass
from decimal import Decimal
from itertools import product
from math import ceil, exp, expm1, fsum, isclose, isfinite, sqrt
from pathlib import Path
from sys import float_info


def assumed(value, meaning):
    return {"tag": "ASSUMPTION", "value": value, "meaning": meaning}


# Numerical inputs live here, including decision thresholds and search domains.
# Zero and one in the equations are mathematical identities or normalization.
# No trial HR, response rate, toxicity rate or human dose enters this model.
PARAMETERS = {
    "g_s": assumed(0.080, "sensitive intrinsic growth per model time"),
    "g_r": assumed(0.052, "escape compartment intrinsic growth per model time"),
    "f": assumed(0.010, "initial escape fraction; initial total is normalized to one"),
    "mu": assumed(0.0004, "mass-conserving conversion S to R per time, not a measured mutation probability"),
    "delivery": assumed(0.70, "fraction of each input accessible to tumor; not measured penetration"),
    "rho": assumed(0.35, "escape-cell susceptibility relative to sensitive cells"),
    "pd": assumed(1.0, "normalized PD-1 input x; not a human dose"),
    "ct": assumed(1.0, "normalized CTLA-4 input y; not a human dose"),
    "ec_p": assumed(0.50, "half-saturation of tumor PD-1 term"),
    "ec_c": assumed(0.70, "half-saturation of tumor CTLA-4 increment"),
    "k_p": assumed(0.135, "maximal PD-1-dependent loss rate"),
    "k_extra": assumed(0.110, "conditional priming increment per time; no single-agent CTLA-4 term"),
    "h_p": assumed(0.18, "maximal PD-1 contribution to dimensionless host harm"),
    "h_c": assumed(0.45, "maximal added CTLA-4 contribution to dimensionless host harm"),
    "hc_p": assumed(0.60, "systemic PD-1 half-saturation for harm"),
    "hc_c": assumed(0.80, "systemic CTLA-4 half-saturation for harm"),
    "limit": assumed(0.40, "maximum allowed instantaneous harm index, not an adverse-event probability"),
    "time": assumed(60.0, "evaluation horizon in arbitrary model time"),
    "long_time": assumed(120.0, "horizon sensitivity test"),
    "target": assumed(0.50, "maximum final total relative to start"),
    "ratio": assumed(0.80, "maximum combination/PD-1-only final total"),
    "dominance": assumed(0.50, "resistant fraction alarm at or above this value"),
    "bounce": assumed(1.20, "rebound alarm at or above this fold from a post-start nadir"),
    "optimistic": assumed({"delivery": 0.95, "mu": 0.00003, "f": 0.003, "rho": 0.58, "limit": 0.51}, "joint optimistic overrides"),
    "worst": assumed({"delivery": 0.38, "mu": 0.006, "f": 0.04, "rho": 0.12, "limit": 0.28}, "joint adverse overrides within chosen grid; not a worst-case bound"),
    "extra_test": assumed((0.0, 0.055, 0.110), "null, half and reference priming increments"),
    "curve": assumed((0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 4.0), "CTLA-4 input readout grid"),
    "domains": assumed({"ct": (0., 4.), "mu": (0., 0.04), "delivery": (0., 1.), "limit": (0., 1.), "f": (0., 0.50), "rho": (0., 1.), "k_extra": (0., 0.25), "ec_c": (0.05, 5.), "time": (1., 180.)}, "one-factor search bounds"),
    "segments": assumed(800, "uniform bracketing intervals per axis"),
    "tol": assumed(1e-10, "absolute numerical boundary tolerance, not biological precision"),
    "test_tol": assumed(1e-9, "consistency test tolerance"),
    "credence": assumed(45, "subjective rubric score for the qualitative E1 stress-test hypothesis only, percent"),
}
assert all(row["tag"] in {"PUBLISHED_RANGE", "ASSUMPTION"} for row in PARAMETERS.values())
P = {key: row["value"] for key, row in PARAMETERS.items()}
REGIMES = {"optimistic": dict(P, **P["optimistic"]), "baseline": P, "worst": dict(P, **P["worst"])}


def sat(z, half):
    return z / (z + half)


def rates(p):
    x, y, d = p["pd"], p["ct"], p["delivery"]
    pressure = sat(d*x, p["ec_p"]) * (p["k_p"] + p["k_extra"] * sat(d*y, p["ec_c"]))
    harm = p["h_p"] * sat(x, p["hc_p"]) + p["h_c"] * sat(y, p["hc_c"])
    return p["g_s"] - pressure, p["g_r"] - p["rho"] * pressure, harm


def state(t, a, b, f, mu):
    """S'=a*S, R'=b*R+mu*S, a already includes -mu. Stable at a=b."""
    s = (1-f) * exp(a*t)
    gap = abs(a-b)
    kernel = t if gap == 0 else -expm1(-gap*t)/gap
    r = f*exp(b*t) + mu*(1-f)*exp(max(a, b)*t)*kernel
    return s, r


def bisect_change(test, lo, hi):
    """Return a two-sided bracket preserving opposite Boolean states."""
    left = test(lo)
    assert left != test(hi)
    while hi-lo > P["tol"]:
        mid = (lo+hi)/2
        if test(mid) == left:
            lo = mid
        else:
            hi = mid
    assert test(lo) != test(hi)
    return lo, hi


@dataclass(frozen=True)
class Outcome:
    total: float | Decimal
    resistant: float | Decimal
    share: float
    nadir_time: float
    nadir: float | Decimal
    rebound: float
    harm: float
    slope: float | Decimal


def outcome(p):
    gs, gr, harm = rates(p)
    mu, f, horizon = p["mu"], p["f"], p["time"]
    def at(t):
        return state(t, gs-mu, gr, f, mu)
    def slope(t):
        s, r = at(t)
        return gs*s + gr*r  # conversion cancels out of total growth
    s, r = at(horizon)
    total = s + r
    # The derivative of this two-mode solution has at most one interior zero.
    # The smaller endpoint wins if the only interior extremum is a maximum.
    if slope(0) < 0 < slope(horizon):
        when = sum(bisect_change(lambda t: slope(t) >= 0, 0., horizon))/2
        nadir = sum(at(when))
    elif total < 1:
        when, nadir = horizon, total
    else:
        when, nadir = 0., 1.
    bounce = total/nadir if 0 < when < horizon else 1.
    assert all(isfinite(z) and z >= 0 for z in (s, r, total, harm, nadir)) and total > 0
    return Outcome(total, r, r/total, when, nadir, bounce, harm, slope(horizon))


def evaluate(p):
    o = outcome(p)
    mono = outcome(dict(p, ct=0.))
    rel = o.total / mono.total
    flags = {"burden": o.total > p["target"], "increment": rel > p["ratio"],
             "rebound": o.rebound >= p["bounce"], "dominance": o.share >= p["dominance"],
             "harm": o.harm > p["limit"]}
    flags["strict"] = any(flags.values())
    return o, mono, rel, flags


def reason(flags):
    return ', '.join(k for k, failed in flags.items() if failed and k != 'strict') or 'pass'


def scan(p, key, bounds):
    """Report all observed flips, not just the first root of a monotone model."""
    lo, hi = bounds
    def flags(x):
        return evaluate(dict(p, **{key: x}))[3]
    prev = flags(lo)
    first = prev.copy()
    changes = {k: [] for k in prev}
    x0 = lo
    for i in range(1, P["segments"]+1):
        x1 = lo + (hi-lo)*i/P["segments"]
        new = flags(x1)
        for gate in new:
            if new[gate] != prev[gate]:
                a, b = bisect_change(lambda z: flags(z)[gate], x0, x1)
                changes[gate].append((a, b, new[gate]))
        prev, x0 = new, x1
    return first, changes


def check():
    def close(x, y):
        assert isclose(x, y, rel_tol=P['test_tol'], abs_tol=P['test_tol']), (x, y)
    for p in REGIMES.values():
        f, t, mu = p['f'], p['time'], p['mu']
        no = outcome(dict(p, pd=0., ct=0., mu=0.))
        close(no.total, (1-f)*exp(p['g_s']*t) + f*exp(p['g_r']*t))
        close(no.harm, 0.)
        close(sum(state(t, -mu, 0., f, mu)), 1.)
        close(state(t, 0., 0., f, mu)[1], f+mu*(1-f)*t)
        close(outcome(dict(p, k_extra=0.)).total, outcome(dict(p, ct=0.)).total)
        close(outcome(dict(p, delivery=0.)).total, outcome(dict(p, pd=0., ct=0.)).total)
        close(outcome(dict(p, delivery=0.)).harm, outcome(p).harm)
        close(outcome(dict(p, rho=1., g_r=p['g_s'])).total, exp(rates(p)[0]*t))
        assert outcome(dict(p, f=0., mu=0.)).resistant == 0.
        assert evaluate(dict(p, k_extra=0.))[3]['increment']
        assert evaluate(dict(p, ct=0.))[3]['increment']
        assert evaluate(dict(p, limit=0.))[3]['harm']
        assert evaluate(dict(p, limit=outcome(p).harm))[3]['harm'] is False
        o = outcome(p)
        assert o.nadir <= min(1., o.total) + P['test_tol']
        if 0 < o.nadir_time < t:
            gs, gr, _ = rates(p)
            s, r = state(o.nadir_time, gs-mu, gr, f, mu)
            close(gs*s+gr*r, 0.)
    # Check nadir/rebound algebra, not a preordained outcome at any horizon.
    for t in (P['long_time'], P['domains']['time'][1]):
        o = outcome(dict(P, time=t))
        if 0 < o.nadir_time < t:
            gs, gr, _ = rates(P)
            s, r = state(o.nadir_time, gs-P['mu'], gr, P['f'], P['mu'])
            close(gs*s + gr*r, 0.)
            close(o.rebound*o.nadir, o.total)
        else:
            close(o.rebound, 1.)


def transitions(rows, gate):
    events = rows[gate]
    return '; '.join(f'{(a+b)/2:.9f} ({"fail" if bad else "pass"} above)' for a, b, bad in events) or 'none'


def capped_modes(p):
    """Maximal pressure under the host cap for the registered regimes."""
    room = p['limit'] - p['h_p']*sat(p['pd'], p['hc_p'])
    if not 0 < room < p['h_c']:
        raise ValueError('This calculation requires a finite positive harm boundary')
    cap = p['hc_c']*room/(p['h_c']-room)
    gs, b, harm = rates(dict(p, ct=cap))
    pressure = p['g_s']-gs
    assert pressure > 0 and isclose(harm, p['limit'], abs_tol=P['test_tol'])
    return cap, pressure, gs-p['mu'], b, p['g_r']/pressure


# Do not merge into P: its v1 fingerprint, analytical solver and stdout are frozen.
EXTENSIONS = {
    'switch': assumed(12., 'induction length in model weeks; no clinical time mapping'),
    'maintenance': assumed(.75, 'multiplicative PD-1 shape factor, both arms; CTLA-4 becomes zero'),
    'tau': assumed(12., 'scale in cumulative normalized delivered input units, not a PK constant'),
    'gain': assumed(.005, 'default enabled memory loss rate; zero when disabled'),
    'gains': assumed((.005, .015, .04), 'weak to strong hypothetical memory rates per model time'),
    'capacities': assumed((.5, 2., 10.), 'shared crowding scales relative to initial total'),
    'step': assumed(.5, 'maximum smooth interval for positive quadrature and nadir search'),
}
V2 = {k: row['value'] for k, row in EXTENSIONS.items()}
SCHEDULES = ('v1', 'induction_maintenance')
SHAPE = 'ASSUMPTION — schedule-shape sensitivity analysis, not clinical time calibration.'


@dataclass(frozen=True)
class Options:
    schedule: str = 'v1'
    capacity: float | None = None
    memory: bool = False
    gain: float = V2['gain']

    def __post_init__(self):
        if self.schedule not in SCHEDULES or type(self.memory) is not bool:
            raise ValueError('invalid schedule or memory flag')
        c = self.capacity
        if c is not None and (type(c) not in (int, float) or not isfinite(c) or c <= 0):
            raise ValueError('capacity must be None or positive and finite')
        if not isfinite(self.gain) or not 0 <= self.gain <= max(V2['gains']):
            raise ValueError('gain outside the registered sensitivity range')

    @property
    def eta(self):
        return self.gain if self.memory else 0.


def inputs(p, opt, t):
    if opt.schedule == 'induction_maintenance' and t >= V2['switch']:
        return p['pd']*V2['maintenance'], 0.
    return p['pd'], p['ct']


def exposure(p, opt, t):
    first = min(t, V2['switch']) if opt.schedule != 'v1' else t
    return p['delivery'] * (first*(p['pd']+p['ct']) + (t-first)*sum(inputs(p, opt, t)))


def memory(p, opt, t):
    return -expm1(-exposure(p, opt, t)/V2['tau']) if opt.memory else 0.


def coefficients(p, opt, t):
    x, y = inputs(p, opt, t)
    gs, b, harm = rates(dict(p, pd=x, ct=y))
    return gs-p['mu'], b-opt.eta*memory(p, opt, t), harm


def limiting_modes(p, opt):
    """Low-density coefficients after the last switch, not actual R'/R."""
    t = V2['switch']
    x, y = inputs(p, opt, t)
    gs, b, _ = rates(dict(p, pd=x, ct=y))
    m = 1. if p['delivery']*(x+y) > 0 else memory(p, opt, t)
    return gs-p['mu'], b-opt.eta*m


# Three-node Gauss-Legendre rule on [0,1]. Positive weights, order six.
_GL = ((.5-sqrt(.15), 5/18), (.5, 4/9), (.5+sqrt(.15), 5/18))


def advance(raw, h, a, b, mu, g, eta, e0, rate):
    """One smooth step for uncrowded U,V and W = g integral(U+V).

    b excludes memory. e0 and rate are exposure / tau and its phase slope.
    Propagate the triangular system by variation of constants, then integrate
    total burden. No subtraction of near-equal growing exponentials or explicit
    stepping of the potentially stiff quadratic crowding term.
    """
    u, v, w = raw

    def B(z):
        # Integral of b - eta*m from this step's start to local time z.
        area = -expm1(-rate*z)/rate if rate else z
        return (b-eta)*z + eta*exp(-e0)*area

    def free(z):
        uz = u*exp(a*z)
        if not eta:
            gap = abs(a-b)
            kernel = -expm1(-gap*z)/gap if gap else z
            return uz, v*exp(b*z) + mu*u*exp(max(a, b)*z)*kernel
        bz = B(z)
        feed = z*fsum(weight*exp(a*z*x + bz - B(z*x)) for x, weight in _GL)
        return uz, v*exp(bz) + mu*u*feed

    inc = g*h*fsum(weight*sum(free(x*h)) for x, weight in _GL) if g else 0.
    return *free(h), w+inc


def extended(p, opt=Options(), step=V2['step']):
    """The unchanged v1 path is authoritative with all extensions disabled."""
    c, horizon, mu = opt.capacity, p['time'], p['mu']
    if opt.schedule == 'v1' and c is None and not opt.eta:
        return outcome(p)
    if not 0 < step <= V2['step']:
        raise ValueError(f"extension step must satisfy 0 < step <= {V2['step']}")
    if not 0 < horizon <= P['domains']['time'][1]:
        raise ValueError('require a registered positive horizon')
    # For small C work in units of C to avoid forming W/C or 1/C. Only
    # rescale dimensional outputs at the end; preserve subnormals via Decimal.
    small = c is not None and c < 1.
    def physical(z):
        if not small:
            return z
        if c < sqrt(float_info.min):
            return Decimal.from_float(z)*Decimal.from_float(c)
        return z*c

    def inverse_size(q):
        # Maximize the reciprocal to avoid forming 1/C at the initial state.
        u, v, w = q
        divisor = c+w if small else (1+w/c if c is not None else 1.)
        return divisor/(u+v)

    raw = 1-p['f'], p['f'], 0.
    when, largest_inverse = 0., inverse_size(raw)
    peak = 0.
    initially_falling = False
    cuts = [0., horizon]
    if opt.schedule != 'v1' and horizon > V2['switch']:
        cuts.insert(1, V2['switch'])
    for start, end in zip(cuts, cuts[1:]):
        x, y = inputs(p, opt, start)
        gs, b, harm = rates(dict(p, pd=x, ct=y))
        peak = max(peak, harm)
        rate = p['delivery']*(x+y)/V2['tau']
        g = p['g_s'] if c is not None else 0.
        n = ceil((end-start)/step)
        for i in range(n):
            t = start+(end-start)*i/n
            right = start+(end-start)*(i+1)/n
            e0 = exposure(p, opt, t)/V2['tau']

            def at(z):
                return advance(raw, z-t, gs-mu, b, mu, g, opt.eta, e0, rate)

            def rising(z, q):
                u, v, w = q
                local = b-opt.eta*memory(p, opt, z)
                mean = (gs*u+local*v)/(u+v)
                # Compare after multiplying by the positive denominator near C=0.
                if small:
                    return mean*(c+w) >= g*(u+v)
                return mean >= (g*(u+v)/(c+w) if c is not None else 0.)

            nxt = at(right)
            falling = not rising(t, raw)
            if t == 0:
                initially_falling = falling
            if falling and rising(right, nxt):
                lo, hi = bisect_change(lambda z: rising(z, at(z)), t, right)
                root = (lo+hi)/2
                candidate = inverse_size(at(root))
                if candidate > largest_inverse:
                    when, largest_inverse = root, candidate
            # Include both endpoints and the kink at the phase boundary.
            if inverse_size(nxt) > largest_inverse:
                when, largest_inverse = right, inverse_size(nxt)
            raw = nxt
    u, v, w = raw
    total, share = 1/inverse_size(raw), v/(u+v)
    minimum = 1/largest_inverse
    bounce = total/minimum if initially_falling and 0 < when < horizon else 1.
    a, b_end, _ = coefficients(p, opt, horizon)
    crowd = g*(u+v)/(c+w) if c is not None else 0.
    slope = total*((a+mu)*(1-share)+b_end*share-crowd)
    assert all(isfinite(x) and x >= 0 for x in (u, v, w, total, minimum, peak, bounce))
    assert total > 0 and minimum > 0 and isfinite(slope)
    return Outcome(physical(total), physical(total*share), share, when,
                   physical(minimum), bounce, peak, physical(slope))


def schedule_table(opt):
    rows = ['| Schedule | Time | Mono | Dual | Dual R | R share | Nadir at | Rebound | Peak H / cap | Harm |',
            '|---|---:|---:|---:|---:|---:|---:|---:|---:|---|']
    for t in (V2['switch'], P['time'], P['long_time'], P['domains']['time'][1]):
        q = dict(P, time=t)
        o = extended(q, opt)
        mono = extended(dict(q, ct=0.), opt)
        status = 'fail' if o.harm > P['limit'] else 'pass'
        rows.append(f'| {opt.schedule} | {t:g} | {mono.total:.8g} | {o.total:.8g} | '
                    f'{o.resistant:.8g} | {o.share:.6f} | {o.nadir_time:.4f} | {o.rebound:.6f} | '
                    f'{o.harm:.4f} / {P["limit"]:g} | {status} |')
    return rows


def sensitivity_table():
    rows = ['| Schedule | C | η | Total | R share | R′(T) | a∞ | b∞ | M3: b∞ positive / R unbounded | Refinement Δ |',
            '|---|---:|---:|---:|---:|---:|---:|---:|---|---:|']
    q = dict(P, time=P['domains']['time'][1])
    for schedule, c, eta in product(SCHEDULES, (None, *V2['capacities']), (0., *V2['gains'])):
        opt = Options(schedule, c, bool(eta), eta)
        o = extended(q, opt)
        fine = extended(q, opt, step=V2['step']/2)
        error = max(abs(o.total-fine.total), abs(o.share-fine.share), abs(o.rebound-fine.rebound))
        assert error < P['test_tol']
        a, b = limiting_modes(q, opt)
        local = coefficients(q, opt, q['time'])[1]
        drag = q['g_s']*o.total/c if c is not None else 0.
        dr = (local-drag)*o.resistant + q['mu']*(o.total-o.resistant)
        # In this grid mu>0, both seeds positive, neither limiting mode is zero.
        assert q['mu'] > 0 and 0 < q['f'] < 1 and a*b != 0
        signs = ('yes' if b > 0 else 'no') + ' / ' + ('yes' if c is None and max(a, b) > 0 else 'no')
        delta = 'analytic' if c is None and not eta and schedule == 'v1' else f'{error:.1e}'
        rows.append(f'| {schedule} | {c} | {eta:g} | {o.total:.7f} | {o.share:.6f} | '
                    f'{dr:+.6e} | {a:+.9f} | {b:+.9f} | {signs} | {delta} |')
    return rows


def supplement():
    switch = Options(schedule='induction_maintenance')
    t = V2['switch']
    left = extended(dict(P, time=t))
    right = extended(dict(P, time=t), switch)
    assert isclose(left.total, right.total, abs_tol=P['test_tol'])
    a, b = limiting_modes(P, switch)
    b0 = limiting_modes(P, Options())[1]
    cap_b = capped_modes(P)[3]
    floor = P['g_r']-P['rho']*sat(P['delivery']*P['pd'], P['ec_p'])*(P['k_p']+P['k_extra'])
    assert 0 < floor < cap_b < b0 < b and a > 0
    lines = ['## Table B — Induction-maintenance schedule', '', SHAPE, '',
             'Baseline assumptions; no crowding or memory. Time is a model coordinate, not clinical follow-up. '
             'Both arms start at x=1; only dual starts at y=1. At 12 model weeks the variant switches to '
             'x=0.75, y=0 in both arms. The two published induction blocks span about 12 weeks but have '
             'different nivolumab schedules (see REPORT §4, M1). This arbitrary reduction tests a shape, not '
             'observed exposure, dose intensity, pharmacokinetics or occupancy. No pulses, delays or treatment stop.', '',
             *schedule_table(Options()), *schedule_table(switch)[2:], '',
             f'At the switch S and R are continuous (dual total {right.total:.7f}, R {right.resistant:.7f}); '
             f'total slope changes from {left.slope:+.7f} to {right.slope:+.7f}. '
             f'Instantaneous dual H falls from {left.harm:.6f} to {coefficients(P, switch, t)[2]:.6f}; '
             'screen the peak, not just maintenance. At time 60, burden and rebound fail even though harm passes.', '',
             '**The schedule toggle does not change the qualitative M3 result.** Without memory or crowding, '
             f'baseline escape still grows without bound. The switch changes the eventual low-density b from {b0:+.9f} '
             f'to {b:+.9f}; sensitive a also becomes positive ({a:+.9f}). No finite induction eliminates the '
             'positive seed here. This does not imply clinical progression.', '',
             '## Table C — Carrying capacity and immune memory', '',
             f'Baseline dual at T={P["domains"]["time"][1]:g}; all combinations. None = uncrowded; η=0 = off. '
             'R′ includes crowding, conversion and current memory, in normalized burden per model time. '
             'a∞ and b∞ are limiting low-density coefficients at the actual modeled inputs, not harm-cap bounds. '
             'M3 separates positive intrinsic escape growth at low density from unlimited absolute R. '
             'Refinement Δ is the largest absolute change in total, share or rebound on halving the step; '
             'small Δ checks resolution, not model validity.', '', *sensitivity_table(), '',
             '### What changes the negative result?', '',
             '- **Capacity:** positive b∞ persists without memory but unbounded growth does not. For these '
             'positive seeds, μ>0 and nonzero limiting modes, the uncrowded dominant exponential rate is '
             'λ=max(a∞,b∞). With finite C the total tends to Cλ/g_s if λ>0 and to zero if λ<0 '
             '(divide by the cumulative uncrowded burden below). When b∞ dominates, R becomes the residual. '
             'When a∞ dominates, ongoing conversion supplies R even if b∞<0.',
             f'- **Memory:** with persistent delivered input, subtract η from limiting b. The no-memory '
             f'saturation floor {floor:+.9f}, harm-cap rate {cap_b:+.9f} and reference rate {b0:+.9f} '
             'are distinct. At η=0.005 the unrestricted positive floor is lost, but escape remains positive '
             'even at the cap. At 0.015 and 0.04 both modes decay at constant reference input. Equality '
             'does not imply exponential decay. These are assumed reversals, not evidence for immunity.',
             '- **Combination:** at η=0.04 the switch makes limiting b negative but not a; the positive '
             'sensitive mode still feeds R. A falling R share or negative b alone is not clearance.', '',
             '### Extension equations and numerical limits', '',
             'The ODE has no fitted clinical inputs. Let N=S+R, q=g_s N/C (zero for None), '
             'E(t)=∫₀ᵗ d(x+y) du with piecewise-constant inputs, m=1−exp(−E/τ) when enabled, else 0. '
             'Use S′=(g_s−K−μ−q)S, R′=(g_r−ρK−ηm−q)R+μS. Equal weighting of delivered inputs, '
             'no forgetting and action only on escape are assumptions. Even if E grows indefinitely, '
             '0≤m≤1 and 0≤ηm≤η; at zero exposure m=0. No memory signal has been measured here.', '',
             'C is a shared logistic scale, not pressure K or a hard ceiling. An untreated S-only population '
             'without conversion equilibrates at C, whereas untreated R alone equilibrates at C g_r/g_s. '
             'For uncrowded U,V put W=g_s∫₀ᵗ(U+V)du. Dividing both by 1+W/C solves the crowded equations. '
             'Thus at fixed positive time, burden is nondecreasing with C, R share is invariant, and C→∞ '
             'recovers the uncrowded solution. This does not impose monotonicity on the rebound metric.', '',
             'Split exactly at the switch. On each smooth step use exponentials, an analytic integrated '
             'memory coefficient and positive three-node Gauss–Legendre quadrature for conversion with '
             'memory and for W. Nonnegative inflow and a positive divisor preserve positivity. For small C '
             'evaluate in units of C and use decimal rescaling for extreme subnormals; only the registered '
             'horizons through 180 are tested. Compare endpoints, the kink and bracketed negative-to-positive '
             'slope crossings. A finite scan may miss close extrema. Rebound is final/global nadir after an '
             'initial fall with an interior minimum, otherwise 1. Peak H ignores cumulative harm.', '',
             'Replacing these assumptions would require linked schedule/exposure histories, longitudinal '
             'lesion and immune measurements, independent evidence of growth limitation, persistence and '
             'waning, plus external validation against simpler models. No aggregate clinical HR identifies them.', '',
             '### Additional assumptions', '', '| Key | Value | Tag | Meaning |', '|---|---|---|---|']
    for key, spec in EXTENSIONS.items():
        lines.append(f'| `{key}` | `{spec["value"]}` | {spec["tag"]} | {spec["meaning"]} |')
    return lines


def render(report):
    check()
    lines = ['# Dual checkpoint stress test — E1 only', '',
             f'**E1 (in silico) · speculative · {P["credence"]}%** subjective confidence that the qualitative access/escape trade-off merits testing, not a response probability. No patient estimates. All numerical inputs and decision limits are ASSUMPTION. The ODE has no fitted clinical inputs. A failed independent recomputation challenges the numerical claims. The ODE does not predict the sign of the clinical interaction; test B1 separately in randomized data.', '',
             'Run `python3 sim/simulate.py` from the repository root. Deterministic standard-library calculation. Inputs and parameter replacement requirements are below. Every row and derived threshold inherits the E1 label.', '',
             '## Table A — Original v1 baseline', '',
             'The following tables through the first input register describe **v1 only**. The original stdout is `v1_stdout.txt`; `--report` also prints the B/C supplement. Custom toggles print a comparison without replacing the suite.', '',
             'Initial total = 1. S = sensitive; R = escape. All inputs/time dimensionless. Mono sets CTLA-4 input to zero. Untreated sets both inputs to zero. The strict screen is deliberately conservative; dominant R can coexist with a tiny total.', '',
             '| Regime | Time | Untreated | PD-1 only | Dual | Dual/mono | R absolute | R share | Nadir (time) | Rebound fold | Host harm / cap | Failed gates |',
             '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|']
    print('E1 only | deterministic | all model inputs ASSUMPTION | internal checks passed')
    print('regime time untreated mono dual dual/mono R Rshare nadir@time bounce harm/cap verdict')
    for name, p in REGIMES.items():
        for t in (p['time'], p['long_time'], p['domains']['time'][1]):
            q = dict(p, time=t)
            o, mono, rel, flags = evaluate(q)
            u = outcome(dict(q, pd=0., ct=0.))
            cells = [name, f'{t:g}', f'{u.total:.6f}', f'{mono.total:.6f}', f'{o.total:.6f}', f'{rel:.6f}', f'{o.resistant:.6f}', f'{o.share:.6f}', f'{o.nadir:.6f} ({o.nadir_time:.4f})', f'{o.rebound:.6f}', f'{o.harm:.6f}/{q["limit"]:.4f}', reason(flags)]
            lines.append('| ' + ' | '.join(cells) + ' |')
            print(' '.join(cells))
    lines += ['', '## Decisions and exposure response', '',
              f'Fail **burden** if final total > {P["target"]}; **increment** if dual/mono > {P["ratio"]}; **dominance** if final R share ≥ {P["dominance"]}; **rebound** if final/nadir ≥ {P["bounce"]} after an initial fall and interior minimum. No interior minimum gives a rebound index of 1, not evidence of response. **Harm** fails if the systemic host index exceeds the regime cap. **Strict** fails on any flag. Harm and burden are incommensurable; no subtraction or clinical therapeutic index.', '',
              '| Baseline CTLA-4 input | Total | R share | Dual/mono | Harm | Failed gates |', '|---:|---:|---:|---:|---:|---|']
    for y in P['curve']:
        o, _, rel, gates = evaluate(dict(P, ct=y))
        lines.append(f'| {y:g} | {o.total:.6f} | {o.share:.6f} | {rel:.6f} | {o.harm:.6f} | {reason(gates)} |')
    lines += ['', '## Numerical failure boundaries', '',
              f'Vary one axis at a time, others fixed to baseline, except the two additional regime-specific CTLA-4 sweeps. Read left to right. Values are midpoints rounded to 9 decimal places, not measured cutoffs. Each detected transition was bracketed on {P["segments"]} equal intervals then bisected to width ≤ {P["tol"]:g}, checking opposite states on both sides. Very narrow islands or exact tangencies can be missed. No transition means none detected on the stated domain. Equality follows the rules above.', '',
              '| Regime / varied axis | Domain | Gate | State at lower bound | Transition(s), direction for increasing axis |', '|---|---|---|---|---|']
    for name, q in REGIMES.items():
        for key, domain in P['domains'].items():
            if name != 'baseline' and key != 'ct':
                continue
            initial, roots = scan(q, key, domain)
            for gate in roots:
                text = transitions(roots, gate)
                start = 'fail' if initial[gate] else 'pass'
                if roots[gate] or gate == 'strict':
                    lines.append(f'| {name} / `{key}` | {domain[0]:g}–{domain[1]:g} | {gate} | {start} | {text} |')
                if gate == 'strict' or (key in ('mu', 'time', 'delivery') and roots[gate]):
                    print(f'{name} {key} {gate}: initially {start}; {text}')
            unchanged = [k + (' fail' if initial[k] else ' pass') for k,v in roots.items() if not v and k != 'strict']
            if unchanged:
                lines.append(f'| {name} / `{key}` | {domain[0]:g}–{domain[1]:g} | unchanged | {", ".join(unchanged)} | none detected |')
            if key == 'ct':
                room = q['limit'] - q['h_p']*sat(q['pd'], q['hc_p'])
                if 0 < room < q['h_c']:
                    analytic = q['hc_c']*room/(q['h_c']-room)
                    if domain[0] < analytic < domain[1]:
                        assert len(roots['harm']) == 1
                        a, b, _ = roots['harm'][0]
                        assert a-P['tol'] <= analytic <= b+P['tol']
    lines += ['', '## Joint stress grid', '', 'Cross all three regime values independently for delivery, conversion, starting R fraction, R susceptibility and harm cap at the reference inputs and time. Vary extra activity separately. Counts are unweighted grid points, not patient frequencies. Failure categories overlap.', '',
              '| Extra activity | Configurations | Strict passes | Pass without dominance veto | Burden failures | Increment failures | Rebounds | Dominance flags | Harm failures |', '|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    axes = ('delivery', 'mu', 'f', 'rho', 'limit')
    levels = [[r[k] for r in REGIMES.values()] for k in axes]
    for gain in P['extra_test']:
        rows = [evaluate(dict(P, k_extra=gain, **dict(zip(axes, v))))[3] for v in product(*levels)]
        counts = [sum(r[k] for r in rows) for k in ('burden','increment','rebound','dominance','harm')]
        passes = sum(not r['strict'] for r in rows)
        relaxed = sum(not any(r[k] for k in ('burden','increment','rebound','harm')) for r in rows)
        lines.append('| ' + ' | '.join(map(str, [gain, len(rows), passes, relaxed, *counts])) + ' |')
        print(f'gain={gain:g}: strict pass {passes}/{len(rows)}, ignoring dominance {relaxed}/{len(rows)}')
    lines += ['', '## Long-run falsification, independent of the grid', '',
              'At fixed PD-1 input and delivery, the pressure cannot exceed `K_inf = F(dx, ec_p) × (k_p + k_extra)` even if the added input saturates. Thus `b = g_r − rho K ≥ b_floor = g_r − rho K_inf`. If b_floor is positive and R starts positive, `R(t) ≥ f exp(b_floor t)`: the model cannot indefinitely suppress escape at **any** added input. A negative floor alone proves nothing. For both modes to decay, `a = g_s − K − mu` and `b` must both be negative. The last two columns test the mathematical harm boundary, not a dose recommendation.', '',
              'For these regimes, both pressure and harm increase with the added input. Over all nonnegative inputs satisfying the harm cap (not just the scanned range), the largest pressure is `K_cap` at the cap. A constant input allowing both compartments to tend to zero exists exactly when `a_cap < 0` and `rho > g_r / K_cap`. Equality leaves a nondecaying mode. This asymptotic test is distinct from the finite-time screen, and is not evidence of clinical clearance.', '',
              '| Regime | K_inf | b_floor | a at harm cap | b at harm cap | K_cap | Critical rho (must exceed) | Both modes can decay under cap? |', '|---|---:|---:|---:|---:|---:|---:|---|']
    for name, q in REGIMES.items():
        upper = sat(q['delivery']*q['pd'], q['ec_p'])*(q['k_p']+q['k_extra'])
        floor = q['g_r']-q['rho']*upper
        _, pressure, a, b, critical = capped_modes(q)
        assert b >= floor and pressure <= upper
        decay = 'yes' if a < 0 and b < 0 else 'no'
        lines.append(f'| {name} | {upper:.9f} | {floor:.9f} | {a:.9f} | {b:.9f} | {pressure:.9f} | {critical:.9f} | {decay} |')
        print(f'{name} long-run escape growth lower bound {floor:.9f}; at harm boundary a={a:.9f}, b={b:.9f}; critical rho={critical:.9f}; both modes can decay under cap: {decay}')
    lines += ['', '## Delivery-only comparison', '',
              'At baseline except delivery, compare relative and absolute differences. A ratio and a difference can order scenarios differently. These are not survival endpoints or measured tissue scores.', '',
              '| Delivery | Mono | Dual | Dual/mono | Mono minus dual | Absolute R (dual) | R share (dual) |', '|---:|---:|---:|---:|---:|---:|---:|']
    for d in sorted(levels[0]):
        o, mono, rel, _ = evaluate(dict(P, delivery=d))
        lines.append(f'| {d:g} | {mono.total:.6f} | {o.total:.6f} | {rel:.6f} | {mono.total-o.total:.6f} | {o.resistant:.6f} | {o.share:.6f} |')
    lines += ['', '## Equations and limits', '',
              '`F(z,h) = z/(h+z)`. For PD-1 input x, CTLA-4 input y and delivery d, `K = F(dx,ec_p) [k_p + k_extra F(dy,ec_c)]`. `S′ = (g_s − K − mu) S`; `R′ = (g_r − rho K) R + mu S`; `(S₀,R₀) = (1−f,f)`. The host index `H = h_p F(x,hc_p) + h_c F(y,hc_c)` uses systemic, not delivered, inputs. Its exact y boundary is `hc_c × room / (h_c − room)`, where `room = limit − h_p F(x,hc_p)` lies between zero and h_c. It is checked against the numerical scan.', '',
              'The triangular linear system is solved analytically including equal rates. Conditional on positive k_extra, extra suppression is built in, not discovered. Zero extra activity is the v1 burden negative control; with memory on, CTLA-4 input also contributes to cumulative exposure independently of k_extra. The v1 model omits time-varying immunity, saturation of tumor growth, stochastic extinction, exposure scheduling, spatial lesions, delayed/cumulative toxicities and competing death. A dominance alarm is a composition change, not necessarily increasing absolute R. A passing finite horizon does not establish durability. The delivery variable is not a measured tissue biomarker.', '',
              '## Replacement data required', '',
              '- Growth, conversion, f and rho: independently annotated longitudinal lesion volumes, paired tumor composition measurements, and pre-existing validated sensitivity data; distinguish conversion from baseline heterogeneity and measurement error. Aggregate survival HRs cannot identify these quantities.',
              '- Delivery, inputs, half-saturation and kill terms: matched exposure, tissue accessibility, target engagement and response data from approved research archives, including monotherapy and combination controls. Test the interaction rather than fixing its sign.',
              '- Host terms: time-stamped trial safety, discontinuation, functional burden and exposure records, including delayed immune events. This host score cannot be translated into event probability without a new validated observation model.',
              '- Horizon, efficacy/safety thresholds and search limits: prespecify with clinicians, patient partners and statisticians before access to held-out outcomes. Challenge the structure in external data before any interpretation.', '',
              '## Input register', '', '| Key | Value | Tag | Meaning |', '|---|---|---|---|']
    for key, spec in PARAMETERS.items():
        lines.append(f'| `{key}` | `{spec["value"]}` | {spec["tag"]} | {spec["meaning"]} |')
    extra = supplement()
    lines += ['', *extra, '', '**Not medical advice. No cure is claimed. Human review required.**', '']
    Path(__file__).with_name('results.md').write_text('\n'.join(lines), encoding='utf-8')
    print('Wrote sim/results.md | numerical brackets and analytic harm checks passed')
    if report:
        print('\n' + '\n'.join(extra))


def main(argv=None):
    if not __debug__:
        raise SystemExit('Run without -O to retain all checks.')
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('--schedule', choices=SCHEDULES, default='v1', help=SHAPE)
    parser.add_argument('--capacity', '--carrying-capacity', default='None',
                        help='shared logistic scale: None or a finite positive number')
    parser.add_argument('--memory', '--immune-memory', choices=('False', 'True'), default='False')
    parser.add_argument('--gain', type=float, choices=V2['gains'], help='requires --memory True')
    parser.add_argument('--report', action='store_true', help='append the fixed B/C supplement to v1 stdout')
    args = parser.parse_args(argv)
    if args.gain is not None and args.memory != 'True':
        parser.error('--gain requires --memory True')
    try:
        c = None if args.capacity == 'None' else float(args.capacity)
        opt = Options(args.schedule, c, args.memory == 'True', args.gain if args.gain is not None else V2['gain'])
    except ValueError as exc:
        parser.error(str(exc))
    if opt == Options():
        render(args.report)
    elif args.report:
        parser.error('--report is the fixed suite; omit custom settings')
    else:
        print(f'E1 only | ASSUMPTION | {opt.schedule} C={c} memory={opt.memory} eta={opt.eta:g}')
        if opt.schedule != 'v1':
            print(SHAPE)
        print('\n'.join(schedule_table(opt)))


if __name__ == '__main__':
    main()
