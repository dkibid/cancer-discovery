# Spatial immune access and dual checkpoint blockade

**Research Proposal / Candidate Hypothesis · v2 · 2026-12-23 · local draft · public release on hold**

**Not medical advice. No cure is claimed. Human review required.**

## 1. Executive summary

**Does baseline spatial immune access modify the incremental 24-month progression-free survival benefit of dual versus single checkpoint blockade?**

**Unknown.** In immunotherapy-naïve, centrally confirmed microsatellite instability-high or mismatch repair-deficient (MSI-H/dMMR) metastatic colorectal cancer, CheckMate 8HW reports 24-month progression-free survival (PFS) of **71% with nivolumab plus ipilimumab vs 56% with nivolumab alone** across lines [23]. This 15 percentage point (pp) difference between rounded estimates is an overall result, not an estimate of how benefit varies with immune access. Neither the treatment nor the comparison is new.

- **A1 · E5 · 80% · reported, not speculative.** Randomized all-lines PFS and overall survival (OS) favor the combination [1,2]. Grade 3–4 treatment-related adverse events (TRAEs) were more frequent in the treated safety population. The calculated excess was **+7.91 pp** (95% CI **+2.21 to +13.58 pp**). Its upper limit fails the proposed safety screen for a marker-guided strategy (§6).
- **H1 / M3 · E1 · 45% · speculative translation.** Stronger immune pressure may reduce total burden early without controlling escape. In the baseline model, escape growth stays positive at the harm cap **and** even in the separate, unconstrained limit of saturating CTLA-4 input. Switching to maintenance preserves this negative result but eliminates the early burden pass. Finite capacity prevents unbounded growth but need not eliminate escape. Sufficient assumed memory reverses the constant-input result; with the switch, persistent sensitive cells still feed escape (§4). None of this establishes a biological mechanism or predicts clinical relapse.
- **B1 · E0 · 18% · speculative.** Test a larger *absolute* 24-month gain at high vs low pretreatment spatial access. A marker that predicts good outcomes equally in both arms is prognostic, not predictive of incremental benefit. The direction could be reversed.

**Decision:** GO only for feasibility and, after separate approvals, blinded assay reproducibility. HOLD any selection strategy: linked tissue and randomized outcomes are unconfirmed, the safety screen is not cleared and independent replication is absent. NO-GO on durable control under the baseline model, delayed intensification, treatment omission or cross-cancer extrapolation from this work. **Broad cure claim: NULL RESULT.** No patient-level analysis, new laboratory experiment or clinical intervention was performed.

[Clinical sources](#8-source-register) · [Simulation tables](sim/results.md) · [X1–X10 access matrix](FEASIBILITY.md) · [Exploratory protocols](APPENDIX.md)

### How to read the evidence

Each scientific claim inherits its ID, evidence level, confidence, speculative status and falsifier wherever repeated. A = bounded empirical observation, H/B = hypothesis, M = calculation. Design choices, feasibility gates, ranks and margins are proposals, not measurements. A corrected report or failed source-data reconstruction defeats a reported number; a new trial can challenge generalization, not change what was reported. Unverified leads are excluded from inference and have no assigned evidentiary weight.

**E0** speculation · **E1** in silico · **E2** in vitro · **E3** animal · **E4** human observational · **E5** randomized trial · **E6** independent replication of the same proposition. Nonrandomized interventions are distinguished from observational studies and conservatively capped at E4. E5 describes the underlying trial design, not the reliability of every secondary source or subgroup inference. A repeated analysis of the same trial is not E6.

**Subjective confidence:** 0–20% speculative; 21–40% plausible but weak; 41–60% computational/in-vitro only; 61–80% stronger but without independent replication; 81–95% requires independent human replication; 96–100% reserved for replicated cure-level evidence. One randomized program without verified independent replication is capped at 80%. No E6 claim here. These scores are not probabilities of cure or treatment success, statistical confidence levels, fitted posteriors or reviewer agreement.

## 2. Bottlenecks and ranked mechanisms

The main threats are immune evasion or suppression despite infiltration, poor delivery despite systemic exposure, heterogeneity across metastases, pre-existing or emerging resistance, and harm despite benefit. These possible explanations (**E0 · 20% · speculative** each) would weaken with preserved recognition and function, adequate measured target-site exposure, concordant regional and metastatic findings, sustained falls in absolute escape burden or follow-up excluding the specified harms, respectively. Require selectivity over normal tissue, plausible bioavailability, controls and practical measurement. Reject “element bingo” and indiscriminate cytotoxicity. Missing safety data never count as evidence of safety.

A1 offers an active randomized comparator and a measurable harm trade-off. The remaining questions are secondary. This order prioritizes research decisions, not therapies for patients. The [appendix](APPENDIX.md) contains the full anchor and hypothesis labels, falsifiers, controls and protocol rankings; no hypothesis inherits its anchor’s evidence.

| Candidate | Bounded anchor | Question to test | Analysis |
|---|---|---|---|
| 1. Dual checkpoint blockade | A1 E5 [1,2] | B1: does access modify the absolute gain? H1: does escape persist after early suppression? | X1 |
| 2. Molecular residual disease | A2 E5 [5] | H2: predictive ctDNA or prognosis alone? | X2 |
| 3. Individualized mRNA vaccine | A3 E5 [8–10] | H3: sustained gain counting early failures? | X3 |
| 4. PD-1 monotherapy | A4 E5 [11] | H4: incremental value of concordant MSI/MMR tests? | X4 |
| 5. HER2 antibody–drug conjugate | A5 E5 [13] | H5: transport beyond breast cancer? | X7 |
| 6. Targeted degradation | A6 E5 [15] | H6: mutant vs wild-type interaction? | X5 |
| 7. Imaging-selected radiopharmaceutical | A7 E5 [16] | H7: weakest lesion vs average uptake? | X8 |
| 8. Metabolic targeting | A8 E5 [17] | H8: preserved function, not just later progression? | X6 |
| 9. CAR-T / NK | A9 E5 for CAR-T [18,19] | H9: could endpoint definitions explain differences? No transfer to NK. | X9 |
| 10. Existing binder scores | A10 E2 [20] | H10: blinded rank validity, not oncology efficacy? | X10 |

## 3. Clinical evidence and the missing interaction

**A1.** CheckMate 8HW was open-label, with PFS by blinded independent central review (BICR). Enrollment used local MSI/MMR testing. Of **707** randomized to the immunotherapy arms across lines, **296/354** on dual treatment and **286/353** on nivolumab were centrally confirmed [1]. The other 125 cannot all be called false positives. The final report's **839** randomized includes all groups and lines [2]; it is not the denominator of any single comparison below.

### 3.1 Absolute efficacy and safety denominators

**Dual** = nivolumab plus ipilimumab; **mono** = nivolumab alone. Efficacy uses centrally confirmed MSI-H/dMMR. Numbers in the population column are analysis cohort sizes, **not** landmark risk sets. Landmark percentages are reported survival estimates, not crude fractions calculated from those sizes. CIs are 95% unless indicated.

| BICR PFS | Population: dual / comparator | Dual | Comparator | Source and median follow-up |
|---|---|---:|---:|---|
| 12 months | All lines, 296 / 286 | 76% | Mono 63% | ASCO GI conference table [23], 47.0 months |
| 24 months | All lines, 296 / 286 | 71% | Mono 56% | Same conference table [23] |
| 36 months | All lines, 296 / 286 | 68% | Mono 51% | Same conference table [23] |
| 24 months | First line, 171 / 84 | 72% (64–79%) | Chemotherapy 14% (6–25%) | NEJM primary report [22], 31.5 months; arm sizes [24] |

The 12/24/36-month series comes from the **conference abstract table**, not a reconstruction from a hazard ratio (HR), an objective response rate or the indexed Lancet abstract. The corresponding Lancet analysis [1] reports a 28 August 2024 cutoff, median follow-up 47.0 months, PFS HR **0.62** (0.48–0.81; P=0.0003), and median PFS not reached vs 39.3 months. The table [23] does not itself specify a calendar cutoff. The separate first-line chemotherapy comparison enrolled 202 vs 101 before central confirmation [24]; its comparator could include targeted therapy [22]. The earlier ASCO GI presentation [24] had 24.3 months of follow-up. ESMO 541P [25] concerns first-line subgroup efficacy and expanded safety; its metadata, not its full table, was available. **[22] is the source for 72% vs 14%.**

**Final OS, same trial.** The indexed final report [2] gives median follow-up of 68.0 months (range 37.6–81.4) across groups and lines. The sponsor [26] gives a 28 May 2026 cutoff for the immunotherapy comparison and 62.8 months (37.6–80.2) for centrally confirmed first-line participants. These are not separate arm-specific follow-up estimates. The HRs below are from [2]; the absolute rates have different sources.

| OS comparison | Centrally confirmed cohorts | Five-year OS: dual vs comparator | Final HR (95% CI) and nominal P |
|---|---|---|---|
| All lines vs mono | 296 / 286 [1,26] | **74% vs 62%**; sponsor Kaplan–Meier figure [26] | **0.61** (0.46–0.82), P=0.0009 |
| First line vs mono | 171 / 170 at baseline [28] | **77% vs 66%**; investigator conference interview [27] | **0.66** (0.44–0.99), P=0.0432 |
| First line vs chemotherapy | 171 / 84 at baseline [24] | **[UNVERIFIED]** supplied 77% (70–83%) vs 46% (34–57%); not used as a result | **0.37** (0.24–0.57), P<0.0001 |

**First-line vs mono:** the point estimate suggests a clinically meaningful effect, but **P=0.0432 did not cross the prespecified P=0.006 boundary** [2]. A nominal CI excluding 1 does not establish definitive OS superiority under that testing plan. Updated PFS HRs were 0.60 vs mono across lines, 0.68 vs mono first line and 0.21 vs chemotherapy first line [2]. Neither HRs nor a shared arm imply equal absolute rates, denominators or follow-up.

The two verified five-year pairs are secondary-source readings of randomized evidence, not independent replications. The earlier exploratory analysis [28] documents first-line central confirmation of 171/202 and 170/201; its follow-up is not the final OS analysis. **[UNVERIFIED]** Exact first-line final OS analysis sets, numbers at risk at five years and the supplied chemotherapy landmarks and intervals require the final tables/curves and analysis plan [2,31]. The indexed abstract does not provide those rates, and the accessible registry record [30] did not supply first-line OS results. Do not infer OS confidence intervals from HR intervals.

**Safety: all lines, all treated, not the 582-person central efficacy set.** The early report [1] and conference table [23] identify the same treated denominators. The final indexed report [2] repeats the severe counts, not every denominator.

| Outcome at earlier analysis | Dual (n=352) | Mono (n=351) | Source |
|---|---:|---:|---|
| Any-grade TRAE | 285/352 (81%) | 249/351 (71%) | [1,23] |
| Grade 3–4 TRAE | **78/352 (22.16%)** | **50/351 (14.25%)** | [1,23]; percentages recalculated |
| Any-grade TRAE leading to discontinuation | 48/352 (14%) | 21/351 (6%) | [23], reported rounded percentages |
| Grade 3–4 TRAE leading to discontinuation | 33/352 (9%) | 14/351 (4%) | [23], subset, not additional events |
| Treatment-related deaths | 2/352 (myocarditis; pneumonitis) | 1/351 (pneumonitis) | [1,23] |

**Calculated severe TRAE difference:** 78/352 − 50/351 = **+7.91 pp** (unadjusted Newcombe 95% CI **+2.21 to +13.58 pp**). For separate Wilson bounds `Li, Ui` on `p1, p0` and `D=p1−p0`, use `D−√[(p1−L1)²+(U0−p0)²]` and `D+√[(U1−p1)²+(p0−L0)²]`. This is a crude treated-population calculation, not adjusted for exposure time, competing risks, or differential follow-up. Never subtract it from a survival HR.

**Final all-lines AE discontinuation, dual vs mono:** [UNVERIFIED — not extracted; available subgroup estimates 17–20% versus 14–32%]. These supplied ranges are unconfirmed leads, not pooled rates. Subgroups can overlap, differ in follow-up or use different definitions. Obtain the final safety table, treated population, arm-specific numerators and denominators, attribution, window and definition of permanent discontinuation of one vs all components. Earlier *treatment-related* discontinuations [23] cannot substitute for final *all-AE* discontinuations.

**Deaths:** [2] reports no **additional** treatment-related deaths since the previous follow-up, not zero cumulative deaths. This is compatible with two vs one already reported [1,23]. Both refer to treated immunotherapy arms across lines; there is no demonstrated population change explaining the statements. **[UNVERIFIED]** Exact final denominator continuity, dates and cumulative case reconciliation require the successive safety tables and adjudication records. Do not silently reset the earlier counts.

### 3.2 Correction and public-release hold

The **Lancet erratum** (PMID 40023649, *Lancet* 2025;405(10480):700) is a *Department of Error* linked to [1], without a PubMed abstract [29]. Publisher-deposited metadata date the erratum to **1 March 2025**. **[UNVERIFIED]** The supplied description says the appendix was corrected as of **27 February 2025**; neither the narrative nor what changed in any main-text figure was available in the indexed records. An erratum date need not be the online correction date. Lancet HRs and counts here are indexed-abstract values pending publisher confirmation. This is a documentation-completeness flag, not an established scientific contradiction or a retraction. **Hold public release** until a reviewer compares the full notice, corrected paper and appendix and recalculates affected results.

### 3.3 Why measure spatial access?

**A1m · E3 · 68% · not speculative within the experimental systems.** Distinct cellular changes under the two checkpoint interventions were observed in murine systems with human melanoma context [3]. A failure to reproduce those differential changes would weaken this premise. **A1s · E4 · 63% · observed:** a retrospective neoadjuvant CRC study characterized immune phenotypes using spatial CD3/CD8 distributions [4]. Poor blinded concordance would undermine transfer of that measurement. **A1p · E4 · 65% · observed:** peritoneal disease with ascites was associated with worse immunotherapy outcomes [21]; test this prognostic alternative in a separate adjusted cohort. None establishes B1. Transfer to the proposed interaction remains **E0 · 18% · speculative**.

## 4. Executed simulation — E1 only

**M1–M4 · E1 · 45% · speculative clinical translation.** The score is for whether the qualitative hypothesis merits testing. Failure of independent numerical reproduction challenges the calculation; inconsistent longitudinal data challenge its applicability. **The ODE has no fitted clinical inputs.** Both model registries tag inputs and thresholds as `ASSUMPTION`. Model time is not clinical follow-up.

### M1. Dynamics and assumptions

For sensitive burden `S`, escape burden `R`, initial state `(1−f,f)`, normalized PD-1 and CTLA-4 inputs `x,y`, and delivery `d`:

```text
F(z,h) = z/(h+z)                  K = F(dx,ec_p)[k_p + k_extra F(dy,ec_c)]
S′ = (g_s − K − μ − q) S         R′ = (g_r − ρK − ηm − q) R + μS
H  = h_p F(x,hc_p) + h_c F(y,hc_c)
```

K is pressure, not capacity. Conversion μ transfers mass; it is not a measured mutation probability. Positive `k_extra` builds in additional suppression, not evidence of biological synergy. H is an instantaneous host index using systemic inputs, not an event probability. Screen the peak over phases. V1 uses constant inputs, `q=ηm=0` and the original analytical two-compartment solution, including equal rates.

**ASSUMPTION — schedule-shape sensitivity analysis, not clinical time calibration.** The *reported trial* [1,2] used nivolumab 240 mg plus ipilimumab 1 mg/kg every three weeks for four doses vs nivolumab 240 mg every two weeks for six doses, followed in both arms by nivolumab 480 mg every four weeks. These are study descriptions, not administration advice. Four three-week or six two-week intervals motivate the **12-model-week** boundary. The model instead sets `x=1` in both arms, `y=1` for dual and `0` for mono until time 12, then `x=0.75, y=0` for both. The 0.75 is an arbitrary shape factor, **not** a measured reduction in dose intensity, drug concentration or receptor occupancy. No pulses, delay, interruptions or finite treatment stop are represented. Randomization compared regimens, not isolated CTLA-4 addition at identical PD-1 exposure.

- **Capacity:** `q=g_s(S+R)/C` for finite positive C, otherwise zero. This shared logistic loss is not a hard ceiling. Divide both uncrowded states `U,V` by `1+(g_s/C)∫(U+V)dt` from 0 to the evaluation time. This preserves positivity and escape share, makes total nondecreasing in C at a fixed time and recovers the uncrowded limit as C grows. It need not order rebound folds.
- **Memory:** `E(t)=∫₀ᵗ d(x+y)du`; enabled `m=1−exp(−E/12)`, otherwise zero. Thus `0≤ηm≤η` for nonnegative delivery and inputs, even as exposure accumulates. `expm1` avoids subtractive cancellation. Equal weighting, no forgetting, and an escape-only loss are unverified assumptions. Under memory, `y` can affect `m` even when `k_extra=0`; that v1 negative control alone no longer removes the entire incremental effect. No gain was tuned to HRs.

### M2. Early suppression is schedule-dependent

The strict screen requires total ≤0.50, dual/mono ≤0.80, escape share <0.50, rebound <1.20-fold and peak H ≤cap. Rebound is final burden divided by the global minimum after an initial fall and an interior minimum; otherwise the index is 1, which does not imply control. See [Tables A and B](sim/results.md).

| Scenario at model time 60 | Mono | Dual | Absolute dual R | R share | Peak H / cap | Failed gates |
|---|---:|---:|---:|---:|---:|---|
| Optimistic, constant | 0.604043 | 0.050679 | 0.000959 | 1.89% | 0.3625 / 0.51 | None |
| Baseline, constant | 1.140206 | 0.192377 | 0.040404 | 21.00% | 0.3625 / 0.40 | None |
| Adverse, constant | 5.480081 | 3.035518 | 2.131881 | 70.23% | 0.3625 / 0.28 | Burden, dominance, harm |
| Baseline, switched only | 1.773380 | 1.218599 | 0.094563 | 7.76% | 0.3625 / 0.40 | Burden, rebound |

At the switch the dual state is continuous (total 0.696586), but its slope changes from −0.020772 to +0.007832. That is the nadir; rebound reaches 1.749388 at time 60. Instantaneous H falls to 0.1000, not the peak used for screening. Constant baseline escape dominates at 89.26, total reaches its nadir at 108.22, and rebound reaches 1.20 only at 141.87. At 120 the rebound is just 1.026816 despite 79.78% escape share. A lower fraction can coexist with *more* absolute escape.

### M3. What survives the extensions?

At fixed baseline x and d, the unrestricted saturation bound is `K_inf=0.142916667`, so `b=g_r−ρK ≥ +0.001979167`. With positive initial escape and nonnegative conversion, `R(t) ≥ f exp(0.001979… t)` in the uncrowded, memory-free model. At the actual harm boundary `K_cap=0.116350849` and `b=+0.011277203`. Saturation is **not** attained at that boundary. A feasible constant input giving simultaneous decay requires and, here, is guaranteed by `g_s−K_cap−μ<0` and `ρ>g_r/K_cap`. Baseline needs ρ above **0.446924112**, not the assumed 0.35; the finite-time screen near **0.127213485** asks a different question. The optimistic regime permits decay; in the adverse regime even the sensitive mode grows at the cap.

**The schedule toggle does not change the qualitative M3 result.** For baseline without crowding or memory, switching changes the limiting escape coefficient from +0.013208333 at constant reference input to +0.027798780. Escape is unbounded in both models. This is not a statement about patient outcomes.

[Table C](sim/results.md) separates the limiting low-density coefficient `b∞` from actual `R′` and unbounded absolute R over **32** baseline configurations:

- Finite C (0.5, 2, 10) breaks the unbounded-growth conclusion even with positive `b∞`. With no memory, at time 180 constant-input total falls from 0.207366 without crowding to 0.073746 at C=2, while escape share stays 98.27%. This is persistence at a different scale, not elimination.
- With persistent input, limiting memory subtracts η from b. At η=0.005 the unrestricted positive floor is lost, but b at the harm cap is still positive. At 0.015 and 0.04 **both** constant-reference modes decay. Those reversals arise from an assumed term, not observed immune memory.
- With the switch and η=0.04, `b∞=−0.012201220` but `a∞=+0.010453659`. Without crowding, sensitive burden grows and supplies escape via μ. At time 180, total is 4.011237 without crowding and 0.284265 at C=2, with the same 1.76% escape share. At C=2 the sensitive burden is then **falling** (`S′/S = a∞−0.08×0.284265/2 ≈ −0.000917`), but persists and still supplies escape. A negative intrinsic b alone does not imply clearance.

### M4. Decision-rule sensitivity and reproduction

V1 strict passes among 243 unweighted combinations were **0, 66, 56** for zero, half and reference extra activity; removing the share veto gives **0, 72, 88**. These are not probabilities. Changing delivery from 0.38 to 0.95 improves dual/mono from 0.378 to 0.111 yet reduces the absolute burden difference from 2.325 to 0.584. Neither predicts the sign of B1. At time 60 the baseline added-input passing window is approximately 0.293308–1.415385, bounded by burden and harm. No passing adverse setting was found on [0,4]. [Full numerical boundaries](sim/results.md) use finite bracketing and bisection; narrow intervals and tangencies can be missed.

[Simulator](sim/simulate.py) · [Verifier](sim/verify.py) · [Frozen v1 stdout](sim/v1_stdout.txt) · [Combined capture](sim/stdout.txt). Standard-library Python, tested with 3.14.10, no network. From the repository root, verify the supplied files **before** regenerating anything. The simulator writes `results.md` beside its script even when stdout is redirected, so run a temporary copy for the comparisons:

```bash
(
  set -eu
  python3 sim/verify.py
  python3 check_report.py
  d=$(mktemp -d)
  trap 'rm -rf -- "$d"' EXIT
  cp sim/simulate.py "$d/"
  python3 "$d/simulate.py" > "$d/v2_default_stdout.txt"
  cmp sim/v1_stdout.txt "$d/v2_default_stdout.txt"
  cmp sim/results.md "$d/results.md"
  python3 "$d/simulate.py" --report > "$d/v2_stdout.txt"
  cmp sim/stdout.txt "$d/v2_stdout.txt"
  cmp sim/results.md "$d/results.md"
  python3 "$d/simulate.py" --schedule induction_maintenance --capacity 2 --memory True --gain 0.015
  cmp sim/results.md "$d/results.md"
)
```

Defaults are `--schedule v1 --capacity None --memory False`. Enabled memory defaults to 0.005. Default and `--report` regenerate the same full Markdown; only `--report` appends B/C to the original stdout. Custom settings print a comparison without replacing the suite. Never regenerate the v1 fixture from v2.

The verifier pins the original parameters, numerical tables and stdout to local commit `e550ca4`, checks transitions and compares 288 configurations at four horizons with direct fourth-order Runge–Kutta integration. The extension solver splits phases and uses positive quadrature for integrated burden and memory-dependent conversion. Its Python interface rejects steps outside `0 < step ≤ 0.5` model time units; the verifier repeats the calculation at 0.25. The analytical v1 path uses no step. Refinement tests do not prove absence of missed extrema or validity of the equations.

## 5. X1 — A randomized test of baseline spatial access

### 5.1 Feasibility and measurement first

**Not publicly executable; requires controlled-access CheckMate 8HW IPD.** The [feasibility matrix](FEASIBILITY.md) identifies the sponsor route, missing variables, study-specific restrictions and observational alternatives. A sharing plan is not access. First obtain a blinded inventory with the full randomized denominator and reasons for missing material. Require consent, governance and a permitted linkage. No request has been submitted.

**B1 assay proposal.** Use tissue collected before randomization. In a separate outcome-blinded calibration archive, define evaluable regions, a reference for intratumoral CD8 signal relative to the invasive margin, and rules for weak/absent margin signal. The score is the fraction of evaluable regions above that reference. Freeze region selection, aggregation across specimens, sampling-site rules and a patient-level high/low cut point before outcomes. No silent substitution of primary for metastatic tissue, no post-treatment ctDNA or survival-to-assay requirement. Before either read, designate one blinded primary reader per patient by a locked allocation rule. Use that first score for the primary class even on disagreement; a missing or failed primary read is unevaluable, never replaced by the second reader. Use the second blinded score for agreement and a prespecified sensitivity analysis. HOLD if the choice of reader changes the decision. Use reference slides, repeat reads and shuffled region labels to check reproducibility and site/batch drift. The score is **not** model delivery d.

**Proposed assay gates, not validated cutoffs:** ≥80% evaluable per arm, ≤10 pp imbalance between arms and continuous-score absolute-agreement intraclass correlation ≥0.80. A high correlation can hide frequent high/low reversals. Define high as score ≥ the locked cut point. Before unblinding, use an independent reference read to identify patients within ±0.05 of that point on the 0–1 scale. On each side of the cut point in that band, require the two blinded readers to assign the same class in ≥90% of patients, with a two-sided Wilson 95% lower limit ≥80%. Count failed paired reads as disagreements. HOLD for absent or imprecise near-boundary data; failure stops the classifier, not the treatment. Agreement does not establish accuracy or exclude selection bias.

### 5.2 Estimand and analysis

Target the centrally confirmed population across lines. Start with all 707 randomized to immunotherapy [1]. By arm, audit when central testing was requested and completed and why it failed; separate discordance from inadequate or unavailable specimens. Check whether early progression or death prevented confirmation. First reconstruct the trial's prespecified aggregate results, then document any differences from the proposed analysis.

Use assignment, not treatment received. Count BICR progression or death from randomization, including early events and nonstarters. Follow through discontinuation, switching and later therapies without censoring solely for those events. Lock event, scan and censoring rules before unblinding. Do not assume post-discontinuation assessments exist.

For marker class `s` and baseline randomization stratum `r`, define the **standardized** interaction:

```text
P(a,s,r) = P(alive and progression-free at 24 months | assigned arm a, s, r)
Δs,r     = P(dual,s,r) − P(mono,s,r)
Δs       = Σᵣ wᵣ Δs,r                  (wᵣ ≥ 0, Σᵣ wᵣ = 1)
J        = Δhigh − Δlow
```

Freeze `wᵣ` as the pooled centrally confirmed baseline stratum proportions before examining outcomes. Use **the same weights** for both arms, both marker classes and independent validation. Otherwise different case mixes can produce an apparent interaction even when the within-stratum gains are identical across marker classes. Require all four marker–arm cells and adequate landmark risk sets in every positive-weight stratum in both studies. HOLD if unsupported; do not drop strata, renormalize or extrapolate after seeing outcomes.

Estimate stratum-specific Kaplan–Meier probabilities, weighting for assay availability and informative censoring under prespecified models. Report observed risk sets, all four standardized probabilities, Δhigh, Δlow and J. For 95% intervals resample patients within assignment and randomization strata, refit the missingness and censoring models and repeat standardization with the fixed target weights. Do not discard unsupported bootstrap samples silently. The patient, not the slide, is the independent unit. Neither a marker main effect nor significance in one subgroup only tests J.

Compare weighted and evaluable-only analyses. Check arm, line, site, ascites, burden, assay success, tissue timing and observed outcomes. Weighting assumes positivity and conditional independence of selection and censoring given the modeled information. Stress-test central confirmation and tissue selection separately, varying missing marker distributions by arm and outcome. Vary post-dropout event risks. Even without dropout, delayed scans can shift recorded progression past month 24: vary progression timing within the last negative to first positive scan interval across that landmark by arm and marker, retaining known deaths. **HOLD causal interpretation** if plausible selection, missingness, scan timing or censoring changes the decision. Continuous score, OS, line and site checks are secondary; prespecify multiplicity control. A high-access subgroup may already fare better on mono, leaving *less* incremental benefit.

### 5.3 Falsification, precision and independent validation

The proposed useful interaction is **+10 pp**. Advance only to independent validation if `Ĵ ≥ +10 pp`, its lower 95% limit is above zero, measurement and support pass and no safety veto applies. An upper limit below +10 pp rejects the useful target, not the therapy. Otherwise HOLD when advancement criteria are unmet. A lower limit above zero does **not** prove J exceeds +10 pp. Even a +10 pp contrast could mean −5 pp in high and −15 pp in low (hypothetical). A selection strategy also requires a separately prespecified meaningful positive gain in the intended group, acceptable harms and independent randomized replication.

For a hypothetical N with four equally sized independent cells, one common stratum, event-free probability 0.5 in each cell as a conservative variance approximation and complete ascertainment, `Var(Ĵ) ≈ Σ pᵢ(1−pᵢ)/nᵢ = 4/N`; `SE ≈ 2/√N`. The two-sided 95% half-width is `1.96 × 2/√N`. This is not the variance formula for the weighted, censored analysis above.

Even if a future interaction study enrolled 582 evaluable participants, the planning half-width would be approximately 16.25 percentage points under the stated assumptions. This is an illustrative calculation, not a proposal for a trial of that size.

The **observed** 296+286 centrally confirmed participants [1] are not known to have evaluable tissue. Approximately `4(z₀.₉₇₅+z₀.₈₀)²/0.10² ≈ 3,140` evaluable participants would be needed for 80% power against zero at two-sided α=5% under the same approximation, not 80% power to pass the full gate. Unequal marker prevalence or evaluability, missing tissue, weighting and censoring reduce effective information. Discontinuation need not censor follow-up, but subsequent loss can bias estimates. Use actual risk sets and survival-design planning before any confirmatory proposal.

**H1 falsification:** only with separate longitudinal absolute burdens, composition, treatment histories, tissue and systemic exposure, target engagement and immune persistence data, compare a frozen model on held-out patients against fixed-composition, time-varying-effect and zero-increment alternatives. Compare absolute residual burden and rebound timing, not share alone. If simpler explanations perform as well or conversion cannot be separated from pre-existing heterogeneity, abandon that attribution. Neither a clinical HR nor a positive B1 validates H1.

**Other analyses:** X2 tests residual-disease prediction and X3 sustained vaccine benefit; their protocols and X4–X10 are in the [appendix](APPENDIX.md). `T+C+S+2I` — **Subjective ordinal heuristic; not a formal value-of-information analysis.** Scores and double weighting of impact are judgment calls, not empirically validated or adjusted for waiting on access.

## 6. Safety veto and replication

For X1, require the **upper limit of the two-sided 95% CI on excess grade 3–4 TRAEs to be strictly below +10 pp** for the aggregate and intended marker population under prespecified comparable windows. The published counts give a calculated aggregate upper limit of +13.58 pp, which **does not clear this proposed screen**. This is not a validated clinical threshold, proof that true excess exceeds 10 pp or a declaration that the regimen is unsafe.

Prespecify a common fixed follow-up window from randomization (including at least the 24-month landmark), regardless of treatment stopping, alongside exposure-based windows. Track delayed deaths and persistent injury beyond that window. Do not infer fixed-window risk from the crude treated counts. HOLD if follow-up or ascertainment is inadequate in either arm or the intended marker population.

A grade 3–4 count excludes fatal grade 5 events, does not identify permanent discontinuations, and can miss persistent functional injury or quality-of-life loss even at lower grades. Report absolute serious, fatal and immune events, attribution, timing, duration, permanent stops and function separately. Reconcile treated vs randomized denominators, differential exposure and follow-up; account for competing death for nonfatal events. Independently adjudicate unresolved fatal, discontinuation and functional signals as separate vetoes. Efficacy cannot override them. Require independent safety oversight and prespecified organ-specific margins for other modalities.

Require independent extraction and code reproduction, blinded remeasurement at a second institution, then locked validation in a nonoverlapping randomized cohort with the same comparison. Only after those steps could a separate prospective proposal undergo clinical, ethical and regulatory review. Any cure assessment would additionally require long off-treatment follow-up, adjudicated relapse, competing mortality, function and late toxicity. No such assessment is established here.

## 7. Limits and outstanding checks

This is a targeted review, not a systematic review or novelty claim. Confirm full protocols, amendments, funding and conflicts, comparator-specific analysis populations, time windows, all unverified items in §3 and the [access matrix](FEASIBILITY.md), and disclose negative results. Do not pool unrelated HRs. The deterministic model lacks spatial lesions, stochastic extinction, delayed immune toxicity, validated pharmacokinetics and any observation model mapping burden to PFS or OS. An internal check cannot establish that its structure is correct.

## 8. Source register

References 1–21 retain the original numbering used in the appendix. Retrieve indexed abstracts by PMID with [NCBI EFetch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39874977,42926106,40023649,39602630&retmode=xml). Conference tables, metadata and secondary sources are distinguished below.

1. [André et al., Lancet 2025 — CheckMate 8HW, dual vs single checkpoint blockade](https://pubmed.ncbi.nlm.nih.gov/39874977/).
2. [Lonardi et al., Annals of Oncology 2026 — same trial, final OS analyses](https://pubmed.ncbi.nlm.nih.gov/42926106/).
3. [Wei et al., Cell 2017 — distinct cellular mechanisms of CTLA-4 and PD-1 blockade](https://pubmed.ncbi.nlm.nih.gov/28803728/).
4. [Zhang et al., 2025 — immunophenotype-guided radiomics, neoadjuvant dMMR/MSI-H CRC](https://pubmed.ncbi.nlm.nih.gov/40759438/).
5. [Powles et al., NEJM 2025 — IMvigor011](https://pubmed.ncbi.nlm.nih.gov/41124204/).
6. [Powles et al., Nature 2021 — exploratory post-surgery urothelial ctDNA analysis](https://pubmed.ncbi.nlm.nih.gov/34135506/).
7. [Tie et al., Nature Medicine 2025 — DYNAMIC-III](https://pubmed.ncbi.nlm.nih.gov/41115959/).
8. [Weber et al., Lancet 2024 — KEYNOTE-942 phase 2b](https://pubmed.ncbi.nlm.nih.gov/38246194/).
9. [Khattak et al., JCO 2026 — same KEYNOTE-942 trial, descriptive five-year update](https://pubmed.ncbi.nlm.nih.gov/42223134/).
10. [Long et al., NEJM 2026 — phase 3 intismeran plus pembrolizumab, NCT05933577](https://pubmed.ncbi.nlm.nih.gov/43013837/).
11. [André et al., NEJM 2020 — KEYNOTE-177](https://pubmed.ncbi.nlm.nih.gov/33264544/).
12. [Marabelle et al., JCO 2020 — KEYNOTE-158 noncolorectal MSI-H/dMMR study](https://pubmed.ncbi.nlm.nih.gov/31682550/).
13. [Modi et al., NEJM 2022 — DESTINY-Breast04](https://pubmed.ncbi.nlm.nih.gov/35665782/).
14. [Meric-Bernstam et al., JCO 2024 — DESTINY-PanTumor02](https://pubmed.ncbi.nlm.nih.gov/37870536/).
15. [Campone et al., NEJM 2025 — VERITAC-2](https://pubmed.ncbi.nlm.nih.gov/40454645/).
16. [Sartor et al., NEJM 2021 — VISION](https://pubmed.ncbi.nlm.nih.gov/34161051/).
17. [Mellinghoff et al., NEJM 2023 — INDIGO](https://pubmed.ncbi.nlm.nih.gov/37272516/).
18. [Locke et al., NEJM 2022 — ZUMA-7](https://pubmed.ncbi.nlm.nih.gov/34891224/).
19. [Bishop et al., NEJM 2022 — BELINDA](https://pubmed.ncbi.nlm.nih.gov/34904798/).
20. [Pacesa et al., Nature 2025 — experimental evidence for designed binding, not clinical oncology efficacy](https://pubmed.ncbi.nlm.nih.gov/40866699/).
21. [Fucà et al., JITC 2022 — ascites and checkpoint inhibitor outcomes](https://pubmed.ncbi.nlm.nih.gov/35110358/).
22. [André et al., NEJM 2024 — CheckMate 8HW first-line chemotherapy comparison, 24-month PFS and CIs](https://pubmed.ncbi.nlm.nih.gov/39602630/).
23. [André et al., ASCO GI 2025, JCO 43(4 suppl), LBA143](https://doi.org/10.1200/JCO.2025.43.4_suppl.LBA143) — [publisher-deposited abstract table](https://api.crossref.org/works/10.1200/JCO.2025.43.4_suppl.LBA143), BICR landmarks and all-treated safety rows.
24. [André et al., ASCO GI 2024, JCO 42(3 suppl), LBA768](https://doi.org/10.1200/JCO.2024.42.3_suppl.LBA768) — earlier first-line randomized and confirmed denominators.
25. [André et al., ESMO 2024, Ann Oncol 35:S451–S452, 541P](https://doi.org/10.1016/j.annonc.2024.08.610) — first-line vs chemotherapy, subgroup efficacy and expanded safety; metadata only.
26. [BMS, CheckMate 8HW efficacy page](https://www.opdivohcp.com/crc/first-line-crc/efficacy) — [all-lines immunotherapy-naïve OS figure, five-year annotation](https://www.opdivohcp.com/assets/buildeasy/us-commercial/opdivo-hcp-us/en/oq-hcp-overhaul/hcp-crc-group/47707_26XOPDCRC%20Chart%202_KMcurves_v7.png.web.540.960.png). Sponsor secondary source.
27. [Lonardi, Targeted Oncology, 30 November 2026](https://www.targetedonc.com/view/lonardi-final-checkmate-8hw-survival-msi-h-dmmr-mcrc) — ESMO interview summary, first-line vs nivolumab. Secondary source.
28. [Elez et al., ASCO 2026, JCO 44(16 suppl), 3532](https://doi.org/10.1200/JCO.2026.44.16_suppl.3532) — exploratory subgroup abstract, first-line central counts, not final OS tables.
29. [Lancet, Department of Error, PMID 40023649](https://pubmed.ncbi.nlm.nih.gov/40023649/) — [publisher-deposited erratum relation](https://api.crossref.org/works/10.1016/S0140-6736%2825%2900352-6), DOI `10.1016/S0140-6736(25)00352-6`.
30. [CheckMate 8HW, ClinicalTrials.gov NCT04008030](https://clinicaltrials.gov/study/NCT04008030) — [public registry record](https://clinicaltrials.gov/api/v2/studies/NCT04008030), not participant data.
31. [Lonardi et al., ESMO 2026, Ann Oncol LBA32](https://doi.org/10.1016/j.annonc.2026.10.023) — same trial, final OS presentation; bibliographic record only.

## 9. Human review and release gate

**Local v2 only.** No push, pull request, publication or merge. Earlier permission for a private v1 snapshot does not extend to v2. Resolve the correction and source gaps before public release. Named oncology, biostatistics and safety reviewers must verify sources, interpretation, reproducibility and privacy. Require fresh explicit owner authorization for any sharing and maintainer approval before any merge. Any future release must remain labeled **Research Proposal / Candidate Hypothesis**. Publication approval would not authorize a study.

**Not medical advice. No cure is claimed. Human review required.**
