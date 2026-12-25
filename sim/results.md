# Dual checkpoint stress test — E1 only

**E1 (in silico) · speculative · 45%** subjective confidence that the qualitative access/escape trade-off merits testing, not a response probability. No patient estimates. All numerical inputs and decision limits are ASSUMPTION. The ODE has no fitted clinical inputs. A failed independent recomputation challenges the numerical claims. The ODE does not predict the sign of the clinical interaction; test B1 separately in randomized data.

Run `python3 sim/simulate.py` from the repository root. Deterministic standard-library calculation. Inputs and parameter replacement requirements are below. Every row and derived threshold inherits the E1 label.

## Table A — Original v1 baseline

The following tables through the first input register describe **v1 only**. The original stdout is `v1_stdout.txt`; `--report` also prints the B/C supplement. Custom toggles print a comparison without replacing the suite.

Initial total = 1. S = sensitive; R = escape. All inputs/time dimensionless. Mono sets CTLA-4 input to zero. Untreated sets both inputs to zero. The strict screen is deliberately conservative; dominant R can coexist with a tiny total.

| Regime | Time | Untreated | PD-1 only | Dual | Dual/mono | R absolute | R share | Nadir (time) | Rebound fold | Host harm / cap | Failed gates |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| optimistic | 60 | 121.101447 | 0.604043 | 0.050679 | 0.083899 | 0.000959 | 0.018922 | 0.050679 (60.0000) | 1.000000 | 0.362500/0.5100 | pass |
| optimistic | 120 | 14684.311016 | 0.366081 | 0.002726 | 0.007448 | 0.000247 | 0.090592 | 0.002726 (120.0000) | 1.000000 | 0.362500/0.5100 | pass |
| optimistic | 180 | 1780990.243796 | 0.223123 | 0.000185 | 0.000829 | 0.000061 | 0.331569 | 0.000185 (180.0000) | 1.000000 | 0.362500/0.5100 | pass |
| baseline | 60 | 119.046199 | 1.140206 | 0.192377 | 0.168721 | 0.040404 | 0.210024 | 0.192377 (60.0000) | 1.000000 | 0.362500/0.4000 | pass |
| baseline | 120 | 14131.768489 | 1.580660 | 0.115389 | 0.073001 | 0.092060 | 0.797822 | 0.112376 (108.2223) | 1.026816 | 0.362500/0.4000 | dominance |
| baseline | 180 | 1676649.951465 | 3.313333 | 0.207366 | 0.062585 | 0.203784 | 0.982730 | 0.112376 (108.2223) | 1.845286 | 0.362500/0.4000 | rebound, dominance |
| worst | 60 | 98.556186 | 5.480081 | 3.035518 | 0.553918 | 2.131881 | 0.702312 | 1.000000 (0.0000) | 1.000000 | 0.362500/0.2800 | burden, dominance, harm |
| worst | 120 | 8667.190247 | 57.436290 | 30.493459 | 0.530909 | 29.642875 | 0.972106 | 1.000000 (0.0000) | 1.000000 | 0.362500/0.2800 | burden, dominance, harm |
| worst | 180 | 741828.376327 | 792.961684 | 393.399256 | 0.496114 | 392.598611 | 0.997965 | 1.000000 (0.0000) | 1.000000 | 0.362500/0.2800 | burden, dominance, harm |

## Decisions and exposure response

Fail **burden** if final total > 0.5; **increment** if dual/mono > 0.8; **dominance** if final R share ≥ 0.5; **rebound** if final/nadir ≥ 1.2 after an initial fall and interior minimum. No interior minimum gives a rebound index of 1, not evidence of response. **Harm** fails if the systemic host index exceeds the regime cap. **Strict** fails on any flag. Harm and burden are incommensurable; no subtraction or clinical therapeutic index.

| Baseline CTLA-4 input | Total | R share | Dual/mono | Harm | Failed gates |
|---:|---:|---:|---:|---:|---|
| 0 | 1.140206 | 0.086306 | 1.000000 | 0.112500 | burden, increment |
| 0.25 | 0.550461 | 0.123704 | 0.482773 | 0.219643 | burden |
| 0.5 | 0.342473 | 0.157029 | 0.300361 | 0.285577 | pass |
| 0.75 | 0.245697 | 0.185672 | 0.215484 | 0.330242 | pass |
| 1 | 0.192377 | 0.210024 | 0.168721 | 0.362500 | pass |
| 1.25 | 0.159513 | 0.230728 | 0.139899 | 0.386890 | pass |
| 1.5 | 0.137589 | 0.248413 | 0.120671 | 0.405978 | harm |
| 2 | 0.110621 | 0.276801 | 0.097018 | 0.433929 | harm |
| 3 | 0.084775 | 0.315317 | 0.074351 | 0.467763 | harm |
| 4 | 0.072539 | 0.339941 | 0.063620 | 0.487500 | harm |

## Numerical failure boundaries

Vary one axis at a time, others fixed to baseline, except the two additional regime-specific CTLA-4 sweeps. Read left to right. Values are midpoints rounded to 9 decimal places, not measured cutoffs. Each detected transition was bracketed on 800 equal intervals then bisected to width ≤ 1e-10, checking opposite states on both sides. Very narrow islands or exact tangencies can be missed. No transition means none detected on the stated domain. Equality follows the rules above.

| Regime / varied axis | Domain | Gate | State at lower bound | Transition(s), direction for increasing axis |
|---|---|---|---|---|
| optimistic / `ct` | 0–4 | burden | fail | 0.033784684 (pass above) |
| optimistic / `ct` | 0–4 | increment | fail | 0.040213702 (pass above) |
| optimistic / `ct` | 0–4 | strict | fail | 0.040213702 (pass above) |
| optimistic / `ct` | 0–4 | unchanged | rebound pass, dominance pass, harm pass | none detected |
| baseline / `ct` | 0–4 | burden | fail | 0.293308212 (pass above) |
| baseline / `ct` | 0–4 | increment | fail | 0.064744017 (pass above) |
| baseline / `ct` | 0–4 | harm | pass | 1.415384615 (fail above) |
| baseline / `ct` | 0–4 | strict | fail | 0.293308212 (pass above); 1.415384615 (fail above) |
| baseline / `ct` | 0–4 | unchanged | rebound pass, dominance pass | none detected |
| baseline / `mu` | 0–0.04 | burden | pass | 0.010132317 (fail above) |
| baseline / `mu` | 0–0.04 | rebound | pass | 0.020860808 (fail above) |
| baseline / `mu` | 0–0.04 | dominance | pass | 0.002532362 (fail above) |
| baseline / `mu` | 0–0.04 | strict | pass | 0.002532362 (fail above) |
| baseline / `mu` | 0–0.04 | unchanged | increment pass, harm pass | none detected |
| baseline / `delivery` | 0–1 | burden | fail | 0.525085147 (pass above) |
| baseline / `delivery` | 0–1 | increment | fail | 0.134434076 (pass above) |
| baseline / `delivery` | 0–1 | strict | fail | 0.525085147 (pass above) |
| baseline / `delivery` | 0–1 | unchanged | rebound pass, dominance pass, harm pass | none detected |
| baseline / `limit` | 0–1 | harm | fail | 0.362500000 (pass above) |
| baseline / `limit` | 0–1 | strict | fail | 0.362500000 (pass above) |
| baseline / `limit` | 0–1 | unchanged | burden pass, increment pass, rebound pass, dominance pass | none detected |
| baseline / `f` | 0–0.5 | burden | pass | 0.161024710 (fail above) |
| baseline / `f` | 0–0.5 | rebound | pass | 0.417766133 (fail above) |
| baseline / `f` | 0–0.5 | dominance | pass | 0.057599486 (fail above) |
| baseline / `f` | 0–0.5 | strict | pass | 0.057599486 (fail above) |
| baseline / `f` | 0–0.5 | unchanged | increment pass, harm pass | none detected |
| baseline / `rho` | 0–1 | rebound | fail | 0.009752874 (pass above) |
| baseline / `rho` | 0–1 | dominance | fail | 0.127213485 (pass above) |
| baseline / `rho` | 0–1 | strict | fail | 0.127213485 (pass above) |
| baseline / `rho` | 0–1 | unchanged | burden pass, increment pass, harm pass | none detected |
| baseline / `k_extra` | 0–0.25 | burden | fail | 0.049893603 (pass above) |
| baseline / `k_extra` | 0–0.25 | increment | fail | 0.013377566 (pass above) |
| baseline / `k_extra` | 0–0.25 | dominance | pass | 0.240244424 (fail above) |
| baseline / `k_extra` | 0–0.25 | strict | fail | 0.049893603 (pass above); 0.240244424 (fail above) |
| baseline / `k_extra` | 0–0.25 | unchanged | rebound pass, harm pass | none detected |
| baseline / `ec_c` | 0.05–5 | burden | pass | 2.386568025 (fail above) |
| baseline / `ec_c` | 0.05–5 | strict | pass | 2.386568025 (fail above) |
| baseline / `ec_c` | 0.05–5 | unchanged | increment pass, rebound pass, dominance pass, harm pass | none detected |
| baseline / `time` | 1–180 | burden | fail | 23.271827225 (pass above) |
| baseline / `time` | 1–180 | increment | fail | 7.020184014 (pass above) |
| baseline / `time` | 1–180 | rebound | pass | 141.871369404 (fail above) |
| baseline / `time` | 1–180 | dominance | pass | 89.261839323 (fail above) |
| baseline / `time` | 1–180 | strict | fail | 23.271827225 (pass above); 89.261839323 (fail above) |
| baseline / `time` | 1–180 | unchanged | harm pass | none detected |
| worst / `ct` | 0–4 | increment | fail | 0.260242783 (pass above) |
| worst / `ct` | 0–4 | rebound | pass | 1.798028642 (fail above) |
| worst / `ct` | 0–4 | harm | pass | 0.474336283 (fail above) |
| worst / `ct` | 0–4 | strict | fail | none |
| worst / `ct` | 0–4 | unchanged | burden fail, dominance fail | none detected |

## Joint stress grid

Cross all three regime values independently for delivery, conversion, starting R fraction, R susceptibility and harm cap at the reference inputs and time. Vary extra activity separately. Counts are unweighted grid points, not patient frequencies. Failure categories overlap.

| Extra activity | Configurations | Strict passes | Pass without dominance veto | Burden failures | Increment failures | Rebounds | Dominance flags | Harm failures |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 243 | 0 | 0 | 243 | 243 | 15 | 45 | 81 |
| 0.055 | 243 | 66 | 72 | 135 | 0 | 24 | 57 | 81 |
| 0.11 | 243 | 56 | 88 | 105 | 0 | 30 | 90 | 81 |

## Long-run falsification, independent of the grid

At fixed PD-1 input and delivery, the pressure cannot exceed `K_inf = F(dx, ec_p) × (k_p + k_extra)` even if the added input saturates. Thus `b = g_r − rho K ≥ b_floor = g_r − rho K_inf`. If b_floor is positive and R starts positive, `R(t) ≥ f exp(b_floor t)`: the model cannot indefinitely suppress escape at **any** added input. A negative floor alone proves nothing. For both modes to decay, `a = g_s − K − mu` and `b` must both be negative. The last two columns test the mathematical harm boundary, not a dose recommendation.

For these regimes, both pressure and harm increase with the added input. Over all nonnegative inputs satisfying the harm cap (not just the scanned range), the largest pressure is `K_cap` at the cap. A constant input allowing both compartments to tend to zero exists exactly when `a_cap < 0` and `rho > g_r / K_cap`. Equality leaves a nondecaying mode. This asymptotic test is distinct from the finite-time screen, and is not evidence of clinical clearance.

| Regime | K_inf | b_floor | a at harm cap | b at harm cap | K_cap | Critical rho (must exceed) | Both modes can decay under cap? |
|---|---:|---:|---:|---:|---:|---:|---|
| optimistic | 0.160517241 | -0.041100000 | -0.072730997 | -0.036566578 | 0.152700997 | 0.340534778 | yes |
| baseline | 0.142916667 | 0.001979167 | -0.036750849 | 0.011277203 | 0.116350849 | 0.446924112 | no |
| worst | 0.105795455 | 0.039304545 | 0.005978000 | 0.043837360 | 0.068022000 | 0.764458560 | no |

## Delivery-only comparison

At baseline except delivery, compare relative and absolute differences. A ratio and a difference can order scenarios differently. These are not survival endpoints or measured tissue scores.

| Delivery | Mono | Dual | Dual/mono | Mono minus dual | Absolute R (dual) | R share (dual) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.38 | 3.739129 | 1.413963 | 0.378153 | 2.325167 | 0.109952 | 0.077762 |
| 0.7 | 1.140206 | 0.192377 | 0.168721 | 0.947829 | 0.040404 | 0.210024 |
| 0.95 | 0.656577 | 0.073033 | 0.111233 | 0.583544 | 0.024746 | 0.338838 |

## Equations and limits

`F(z,h) = z/(h+z)`. For PD-1 input x, CTLA-4 input y and delivery d, `K = F(dx,ec_p) [k_p + k_extra F(dy,ec_c)]`. `S′ = (g_s − K − mu) S`; `R′ = (g_r − rho K) R + mu S`; `(S₀,R₀) = (1−f,f)`. The host index `H = h_p F(x,hc_p) + h_c F(y,hc_c)` uses systemic, not delivered, inputs. Its exact y boundary is `hc_c × room / (h_c − room)`, where `room = limit − h_p F(x,hc_p)` lies between zero and h_c. It is checked against the numerical scan.

The triangular linear system is solved analytically including equal rates. Conditional on positive k_extra, extra suppression is built in, not discovered. Zero extra activity is the v1 burden negative control; with memory on, CTLA-4 input also contributes to cumulative exposure independently of k_extra. The v1 model omits time-varying immunity, saturation of tumor growth, stochastic extinction, exposure scheduling, spatial lesions, delayed/cumulative toxicities and competing death. A dominance alarm is a composition change, not necessarily increasing absolute R. A passing finite horizon does not establish durability. The delivery variable is not a measured tissue biomarker.

## Replacement data required

- Growth, conversion, f and rho: independently annotated longitudinal lesion volumes, paired tumor composition measurements, and pre-existing validated sensitivity data; distinguish conversion from baseline heterogeneity and measurement error. Aggregate survival HRs cannot identify these quantities.
- Delivery, inputs, half-saturation and kill terms: matched exposure, tissue accessibility, target engagement and response data from approved research archives, including monotherapy and combination controls. Test the interaction rather than fixing its sign.
- Host terms: time-stamped trial safety, discontinuation, functional burden and exposure records, including delayed immune events. This host score cannot be translated into event probability without a new validated observation model.
- Horizon, efficacy/safety thresholds and search limits: prespecify with clinicians, patient partners and statisticians before access to held-out outcomes. Challenge the structure in external data before any interpretation.

## Input register

| Key | Value | Tag | Meaning |
|---|---|---|---|
| `g_s` | `0.08` | ASSUMPTION | sensitive intrinsic growth per model time |
| `g_r` | `0.052` | ASSUMPTION | escape compartment intrinsic growth per model time |
| `f` | `0.01` | ASSUMPTION | initial escape fraction; initial total is normalized to one |
| `mu` | `0.0004` | ASSUMPTION | mass-conserving conversion S to R per time, not a measured mutation probability |
| `delivery` | `0.7` | ASSUMPTION | fraction of each input accessible to tumor; not measured penetration |
| `rho` | `0.35` | ASSUMPTION | escape-cell susceptibility relative to sensitive cells |
| `pd` | `1.0` | ASSUMPTION | normalized PD-1 input x; not a human dose |
| `ct` | `1.0` | ASSUMPTION | normalized CTLA-4 input y; not a human dose |
| `ec_p` | `0.5` | ASSUMPTION | half-saturation of tumor PD-1 term |
| `ec_c` | `0.7` | ASSUMPTION | half-saturation of tumor CTLA-4 increment |
| `k_p` | `0.135` | ASSUMPTION | maximal PD-1-dependent loss rate |
| `k_extra` | `0.11` | ASSUMPTION | conditional priming increment per time; no single-agent CTLA-4 term |
| `h_p` | `0.18` | ASSUMPTION | maximal PD-1 contribution to dimensionless host harm |
| `h_c` | `0.45` | ASSUMPTION | maximal added CTLA-4 contribution to dimensionless host harm |
| `hc_p` | `0.6` | ASSUMPTION | systemic PD-1 half-saturation for harm |
| `hc_c` | `0.8` | ASSUMPTION | systemic CTLA-4 half-saturation for harm |
| `limit` | `0.4` | ASSUMPTION | maximum allowed instantaneous harm index, not an adverse-event probability |
| `time` | `60.0` | ASSUMPTION | evaluation horizon in arbitrary model time |
| `long_time` | `120.0` | ASSUMPTION | horizon sensitivity test |
| `target` | `0.5` | ASSUMPTION | maximum final total relative to start |
| `ratio` | `0.8` | ASSUMPTION | maximum combination/PD-1-only final total |
| `dominance` | `0.5` | ASSUMPTION | resistant fraction alarm at or above this value |
| `bounce` | `1.2` | ASSUMPTION | rebound alarm at or above this fold from a post-start nadir |
| `optimistic` | `{'delivery': 0.95, 'mu': 3e-05, 'f': 0.003, 'rho': 0.58, 'limit': 0.51}` | ASSUMPTION | joint optimistic overrides |
| `worst` | `{'delivery': 0.38, 'mu': 0.006, 'f': 0.04, 'rho': 0.12, 'limit': 0.28}` | ASSUMPTION | joint adverse overrides within chosen grid; not a worst-case bound |
| `extra_test` | `(0.0, 0.055, 0.11)` | ASSUMPTION | null, half and reference priming increments |
| `curve` | `(0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 4.0)` | ASSUMPTION | CTLA-4 input readout grid |
| `domains` | `{'ct': (0.0, 4.0), 'mu': (0.0, 0.04), 'delivery': (0.0, 1.0), 'limit': (0.0, 1.0), 'f': (0.0, 0.5), 'rho': (0.0, 1.0), 'k_extra': (0.0, 0.25), 'ec_c': (0.05, 5.0), 'time': (1.0, 180.0)}` | ASSUMPTION | one-factor search bounds |
| `segments` | `800` | ASSUMPTION | uniform bracketing intervals per axis |
| `tol` | `1e-10` | ASSUMPTION | absolute numerical boundary tolerance, not biological precision |
| `test_tol` | `1e-09` | ASSUMPTION | consistency test tolerance |
| `credence` | `45` | ASSUMPTION | subjective rubric score for the qualitative E1 stress-test hypothesis only, percent |

## Table B — Induction-maintenance schedule

ASSUMPTION — schedule-shape sensitivity analysis, not clinical time calibration.

Baseline assumptions; no crowding or memory. Time is a model coordinate, not clinical follow-up. Both arms start at x=1; only dual starts at y=1. At 12 model weeks the variant switches to x=0.75, y=0 in both arms. The two published induction blocks span about 12 weeks but have different nivolumab schedules (see REPORT §4, M1). This arbitrary reduction tests a shape, not observed exposure, dose intensity, pharmacokinetics or occupancy. No pulses, delays or treatment stop.

| Schedule | Time | Mono | Dual | Dual R | R share | Nadir at | Rebound | Peak H / cap | Harm |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| v1 | 12 | 1.0191065 | 0.69658561 | 0.016033126 | 0.023017 | 12.0000 | 1.000000 | 0.3625 / 0.4 | pass |
| v1 | 60 | 1.1402063 | 0.19237722 | 0.040403907 | 0.210024 | 60.0000 | 1.000000 | 0.3625 / 0.4 | pass |
| v1 | 120 | 1.5806602 | 0.11538932 | 0.092060142 | 0.797822 | 108.2223 | 1.026816 | 0.3625 / 0.4 | pass |
| v1 | 180 | 3.3133328 | 0.20736554 | 0.20378432 | 0.982730 | 108.2223 | 1.845286 | 0.3625 / 0.4 | pass |
| induction_maintenance | 12 | 1.0191065 | 0.69658561 | 0.016033126 | 0.023017 | 12.0000 | 1.000000 | 0.3625 / 0.4 | pass |
| induction_maintenance | 60 | 1.7733802 | 1.2185988 | 0.094563388 | 0.077600 | 12.0000 | 1.749388 | 0.3625 / 0.4 | pass |
| induction_maintenance | 120 | 3.867623 | 2.6948163 | 0.59017559 | 0.219004 | 12.0000 | 3.868608 | 0.3625 / 0.4 | pass |
| induction_maintenance | 180 | 10.142264 | 7.2357596 | 3.2950363 | 0.455382 | 12.0000 | 10.387466 | 0.3625 / 0.4 | pass |

At the switch S and R are continuous (dual total 0.6965856, R 0.0160331); total slope changes from -0.0207719 to +0.0078322. Instantaneous dual H falls from 0.362500 to 0.100000; screen the peak, not just maintenance. At time 60, burden and rebound fail even though harm passes.

**The schedule toggle does not change the qualitative M3 result.** Without memory or crowding, baseline escape still grows without bound. The switch changes the eventual low-density b from +0.013208333 to +0.027798780; sensitive a also becomes positive (+0.010453659). No finite induction eliminates the positive seed here. This does not imply clinical progression.

## Table C — Carrying capacity and immune memory

Baseline dual at T=180; all combinations. None = uncrowded; η=0 = off. R′ includes crowding, conversion and current memory, in normalized burden per model time. a∞ and b∞ are limiting low-density coefficients at the actual modeled inputs, not harm-cap bounds. M3 separates positive intrinsic escape growth at low density from unlimited absolute R. Refinement Δ is the largest absolute change in total, share or rebound on halving the step; small Δ checks resolution, not model validity.

| Schedule | C | η | Total | R share | R′(T) | a∞ | b∞ | M3: b∞ positive / R unbounded | Refinement Δ |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| v1 | None | 0 | 0.2073655 | 0.982730 | +2.693084e-03 | -0.031233333 | +0.013208333 | yes / yes | analytic |
| v1 | None | 0.005 | 0.0937615 | 0.961805 | +7.416619e-04 | -0.031233333 | +0.008208333 | yes / yes | 1.1e-15 |
| v1 | None | 0.015 | 0.0217740 | 0.835527 | -3.116289e-05 | -0.031233333 | -0.001791667 | no / no | 1.1e-15 |
| v1 | None | 0.04 | 0.0040994 | 0.126395 | -1.244935e-05 | -0.031233333 | -0.026791667 | no / no | 3.3e-16 |
| v1 | 0.5 | 0 | 0.0251427 | 0.982730 | +2.271334e-04 | -0.031233333 | +0.013208333 | yes / no | 1.4e-14 |
| v1 | 0.5 | 0.005 | 0.0127425 | 0.961805 | +7.580707e-05 | -0.031233333 | +0.008208333 | yes / no | 6.7e-16 |
| v1 | 0.5 | 0.015 | 0.0032983 | 0.835527 | -6.174735e-06 | -0.031233333 | -0.001791667 | no / no | 1.1e-15 |
| v1 | 0.5 | 0.04 | 0.0006602 | 0.126395 | -2.013667e-06 | -0.031233333 | -0.026791667 | no / no | 3.3e-16 |
| v1 | 2.0 | 0 | 0.0737460 | 0.982730 | +7.439674e-04 | -0.031233333 | +0.013208333 | yes / no | 1.7e-14 |
| v1 | 2.0 | 0.005 | 0.0362077 | 0.961805 | +2.359691e-04 | -0.031233333 | +0.008208333 | yes / no | 4.4e-16 |
| v1 | 2.0 | 0.015 | 0.0090709 | 0.835527 | -1.573221e-05 | -0.031233333 | -0.001791667 | no / no | 1.1e-15 |
| v1 | 2.0 | 0.04 | 0.0017805 | 0.126395 | -5.423143e-06 | -0.031233333 | -0.026791667 | no / no | 3.3e-16 |
| v1 | 10.0 | 0 | 0.1522086 | 0.982730 | +1.794614e-03 | -0.031233333 | +0.013208333 | yes / no | 2.3e-14 |
| v1 | 10.0 | 0.005 | 0.0711441 | 0.961805 | +5.238110e-04 | -0.031233333 | +0.008208333 | yes / no | 1.3e-15 |
| v1 | 10.0 | 0.015 | 0.0170098 | 0.835527 | -2.627839e-05 | -0.031233333 | -0.001791667 | no / no | 1.1e-15 |
| v1 | 10.0 | 0.04 | 0.0032522 | 0.126395 | -9.887368e-06 | -0.031233333 | -0.026791667 | no / no | 3.3e-16 |
| induction_maintenance | None | 0 | 7.2357596 | 0.455382 | +9.317428e-02 | +0.010453659 | +0.027798780 | yes / yes | 8.8e-13 |
| induction_maintenance | None | 0.005 | 5.5760920 | 0.293282 | +3.886200e-02 | +0.010453659 | +0.022798780 | yes / yes | 4.9e-13 |
| induction_maintenance | None | 0.015 | 4.4085290 | 0.106114 | +7.564743e-03 | +0.010453659 | +0.012798780 | yes / yes | 4.8e-13 |
| induction_maintenance | None | 0.04 | 4.0112374 | 0.017579 | +7.163785e-04 | +0.010453659 | -0.012201220 | no / yes | 4.6e-13 |
| induction_maintenance | 0.5 | 0 | 0.1023965 | 0.455382 | +5.545988e-04 | +0.010453659 | +0.027798780 | yes / no | 4.2e-15 |
| induction_maintenance | 0.5 | 0.005 | 0.0885217 | 0.293282 | +2.492330e-04 | +0.010453659 | +0.022798780 | yes / no | 1.4e-14 |
| induction_maintenance | 0.5 | 0.015 | 0.0779222 | 0.106114 | +3.061990e-05 | +0.010453659 | +0.012798780 | yes / no | 5.0e-15 |
| induction_maintenance | 0.5 | 0.04 | 0.0750556 | 0.017579 | -2.440290e-06 | +0.010453659 | -0.012201220 | no / no | 2.3e-15 |
| induction_maintenance | 2.0 | 0 | 0.3929056 | 0.455382 | +2.247431e-03 | +0.010453659 | +0.027798780 | yes / no | 1.3e-14 |
| induction_maintenance | 2.0 | 0.005 | 0.3379899 | 0.293282 | +1.015436e-03 | +0.010453659 | +0.022798780 | yes / no | 1.4e-14 |
| induction_maintenance | 2.0 | 0.015 | 0.2959934 | 0.106114 | +1.360310e-04 | +0.010453659 | +0.012798780 | yes / no | 9.0e-15 |
| induction_maintenance | 2.0 | 0.04 | 0.2842654 | 0.017579 | -6.052783e-06 | +0.010453659 | -0.012201220 | no / no | 9.5e-15 |
| induction_maintenance | 10.0 | 0 | 1.6139703 | 0.455382 | +1.129316e-02 | +0.010453659 | +0.027798780 | yes / no | 1.0e-13 |
| induction_maintenance | 10.0 | 0.005 | 1.3601680 | 0.293282 | +5.138840e-03 | +0.010453659 | +0.022798780 | yes / no | 6.0e-14 |
| induction_maintenance | 10.0 | 0.015 | 1.1666472 | 0.106114 | +8.464666e-04 | +0.010453659 | +0.012798780 | yes / no | 7.2e-14 |
| induction_maintenance | 10.0 | 0.04 | 1.1074106 | 0.017579 | +2.530915e-05 | +0.010453659 | -0.012201220 | no / no | 7.5e-14 |

### What changes the negative result?

- **Capacity:** positive b∞ persists without memory but unbounded growth does not. For these positive seeds, μ>0 and nonzero limiting modes, the uncrowded dominant exponential rate is λ=max(a∞,b∞). With finite C the total tends to Cλ/g_s if λ>0 and to zero if λ<0 (divide by the cumulative uncrowded burden below). When b∞ dominates, R becomes the residual. When a∞ dominates, ongoing conversion supplies R even if b∞<0.
- **Memory:** with persistent delivered input, subtract η from limiting b. The no-memory saturation floor +0.001979167, harm-cap rate +0.011277203 and reference rate +0.013208333 are distinct. At η=0.005 the unrestricted positive floor is lost, but escape remains positive even at the cap. At 0.015 and 0.04 both modes decay at constant reference input. Equality does not imply exponential decay. These are assumed reversals, not evidence for immunity.
- **Combination:** at η=0.04 the switch makes limiting b negative but not a; the positive sensitive mode still feeds R. A falling R share or negative b alone is not clearance.

### Extension equations and numerical limits

The ODE has no fitted clinical inputs. Let N=S+R, q=g_s N/C (zero for None), E(t)=∫₀ᵗ d(x+y) du with piecewise-constant inputs, m=1−exp(−E/τ) when enabled, else 0. Use S′=(g_s−K−μ−q)S, R′=(g_r−ρK−ηm−q)R+μS. Equal weighting of delivered inputs, no forgetting and action only on escape are assumptions. Even if E grows indefinitely, 0≤m≤1 and 0≤ηm≤η; at zero exposure m=0. No memory signal has been measured here.

C is a shared logistic scale, not pressure K or a hard ceiling. An untreated S-only population without conversion equilibrates at C, whereas untreated R alone equilibrates at C g_r/g_s. For uncrowded U,V put W=g_s∫₀ᵗ(U+V)du. Dividing both by 1+W/C solves the crowded equations. Thus at fixed positive time, burden is nondecreasing with C, R share is invariant, and C→∞ recovers the uncrowded solution. This does not impose monotonicity on the rebound metric.

Split exactly at the switch. On each smooth step use exponentials, an analytic integrated memory coefficient and positive three-node Gauss–Legendre quadrature for conversion with memory and for W. Nonnegative inflow and a positive divisor preserve positivity. For small C evaluate in units of C and use decimal rescaling for extreme subnormals; only the registered horizons through 180 are tested. Compare endpoints, the kink and bracketed negative-to-positive slope crossings. A finite scan may miss close extrema. Rebound is final/global nadir after an initial fall with an interior minimum, otherwise 1. Peak H ignores cumulative harm.

Replacing these assumptions would require linked schedule/exposure histories, longitudinal lesion and immune measurements, independent evidence of growth limitation, persistence and waning, plus external validation against simpler models. No aggregate clinical HR identifies them.

### Additional assumptions

| Key | Value | Tag | Meaning |
|---|---|---|---|
| `switch` | `12.0` | ASSUMPTION | induction length in model weeks; no clinical time mapping |
| `maintenance` | `0.75` | ASSUMPTION | multiplicative PD-1 shape factor, both arms; CTLA-4 becomes zero |
| `tau` | `12.0` | ASSUMPTION | scale in cumulative normalized delivered input units, not a PK constant |
| `gain` | `0.005` | ASSUMPTION | default enabled memory loss rate; zero when disabled |
| `gains` | `(0.005, 0.015, 0.04)` | ASSUMPTION | weak to strong hypothetical memory rates per model time |
| `capacities` | `(0.5, 2.0, 10.0)` | ASSUMPTION | shared crowding scales relative to initial total |
| `step` | `0.5` | ASSUMPTION | maximum smooth interval for positive quadrature and nadir search |

**Not medical advice. No cure is claimed. Human review required.**
