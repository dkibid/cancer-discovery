# Dual checkpoint stress test — E1 only

**E1 (in silico) · speculative · 45%** subjective confidence that the qualitative access/escape trade-off merits testing, not a response probability. No patient estimates. All numerical inputs and decision limits are ASSUMPTION. No fitting or PUBLISHED_RANGE inputs. A failed independent recomputation invalidates the numerical claims; lack of the predicted interaction in sufficiently precise randomized data rejects translation.

Run `python3 sim/simulate.py` from the repository root. Deterministic standard-library calculation. Inputs and parameter replacement requirements are below. Every row and derived threshold inherits the E1 label.

## Matched comparisons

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
| baseline / `k_extra` | 0–0.25 | unchanged | increment pass, rebound pass, harm pass | none detected |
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
| worst / `ct` | 0–4 | rebound | fail | 1.798028642 (fail above) |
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

The triangular linear system is solved analytically including equal rates. Conditional on positive k_extra, extra suppression is built in, not discovered. Zero extra activity is the negative control. The model omits time-varying immunity, saturation of tumor growth, stochastic extinction, exposure scheduling, spatial lesions, delayed/cumulative toxicities and competing death. A dominance alarm is a composition change, not necessarily increasing absolute R. A passing finite horizon does not establish durability. The delivery variable is not a measured tissue biomarker.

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

**Not medical advice. No cure is claimed. Human review required.**
