#!/usr/bin/env python3
"""E1 only: deterministic, unitless stress test; no patient dosing or fitting.

Run from the project root: python3 sim/simulate.py
Python standard library only. No network, patient records, or external files.
"""
from dataclasses import dataclass
from itertools import product
from math import exp, expm1, isclose, isfinite
from pathlib import Path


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
    total: float
    resistant: float
    share: float
    nadir_time: float
    nadir: float
    rebound: float
    harm: float
    slope: float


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


def main():
    if not __debug__:
        raise SystemExit('Run without -O to retain all checks.')
    check()
    lines = ['# Dual checkpoint stress test — E1 only', '',
             f'**E1 (in silico) · speculative · {P["credence"]}%** subjective confidence that the qualitative access/escape trade-off merits testing, not a response probability. No patient estimates. All numerical inputs and decision limits are ASSUMPTION. No fitting or PUBLISHED_RANGE inputs. A failed independent recomputation invalidates the numerical claims; lack of the predicted interaction in sufficiently precise randomized data rejects translation.', '',
             'Run `python3 sim/simulate.py` from the repository root. Deterministic standard-library calculation. Inputs and parameter replacement requirements are below. Every row and derived threshold inherits the E1 label.', '',
             '## Matched comparisons', '',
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
              'The triangular linear system is solved analytically including equal rates. Conditional on positive k_extra, extra suppression is built in, not discovered. Zero extra activity is the negative control. The model omits time-varying immunity, saturation of tumor growth, stochastic extinction, exposure scheduling, spatial lesions, delayed/cumulative toxicities and competing death. A dominance alarm is a composition change, not necessarily increasing absolute R. A passing finite horizon does not establish durability. The delivery variable is not a measured tissue biomarker.', '',
              '## Replacement data required', '',
              '- Growth, conversion, f and rho: independently annotated longitudinal lesion volumes, paired tumor composition measurements, and pre-existing validated sensitivity data; distinguish conversion from baseline heterogeneity and measurement error. Aggregate survival HRs cannot identify these quantities.',
              '- Delivery, inputs, half-saturation and kill terms: matched exposure, tissue accessibility, target engagement and response data from approved research archives, including monotherapy and combination controls. Test the interaction rather than fixing its sign.',
              '- Host terms: time-stamped trial safety, discontinuation, functional burden and exposure records, including delayed immune events. This host score cannot be translated into event probability without a new validated observation model.',
              '- Horizon, efficacy/safety thresholds and search limits: prespecify with clinicians, patient partners and statisticians before access to held-out outcomes. Challenge the structure in external data before any interpretation.', '',
              '## Input register', '', '| Key | Value | Tag | Meaning |', '|---|---|---|---|']
    for key, spec in PARAMETERS.items():
        lines.append(f'| `{key}` | `{spec["value"]}` | {spec["tag"]} | {spec["meaning"]} |')
    lines += ['', '**Not medical advice. No cure is claimed. Human review required.**', '']
    Path(__file__).with_name('results.md').write_text('\n'.join(lines), encoding='utf-8')
    print('Wrote sim/results.md | numerical brackets and analytic harm checks passed')


if __name__ == '__main__':
    main()
