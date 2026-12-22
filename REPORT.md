# Cancer Discovery Program — Candidate Hypothesis Report

**Status: RESEARCH PROPOSAL / CANDIDATE HYPOTHESIS** · **Broad cure claim: NULL RESULT**

**Research snapshot:** 2026-12-23 · Private draft for specialist review · Public release on hold pending correction check (§3)

**Not medical advice. No cure is claimed. Human review required.**

## 1. Executive summary

**The research question is who gains enough from adding CTLA-4 blockade to PD-1 blockade to justify its added harm.** Start with immunotherapy-naïve, centrally confirmed microsatellite instability-high or mismatch repair-deficient (MSI-H/dMMR) metastatic colorectal cancer. Compare upfront nivolumab plus ipilimumab with nivolumab alone, across treatment lines. The drugs and comparison are not new. The proposed discovery is a testable boundary on *durable incremental benefit*, not a new indication or clinical selection rule.

- **Human anchor A1:** CheckMate 8HW reported better progression-free survival (PFS) and overall survival (OS) across lines, but more grade 3–4 treatment-related adverse events. The first-line-only OS comparison with nivolumab did not meet its prespecified significance threshold. These are not independent replications.
- **Lead hypothesis H1:** If tumor immune access is limited or a relatively insensitive population survives, stronger immune pressure can lower total burden at first without controlling the residual population. The baseline model passes at time 60, becomes resistance-dominated at 89.26, and rebounds 20% above its minimum at 141.87. **E1 only.** No time unit represents a clinical day or month.
- **Proposed bridge B1:** Test whether a baseline spatial immune-access score modifies the *randomized* 24-month PFS gain. The score is neither the model's delivery factor nor an established way to select treatment. A marker associated with outcomes in both arms equally would not qualify.
- **Decision:** GO for an archive feasibility audit and a blinded measurement study. HOLD biomarker-guided treatment assignment, delayed intensification and cross-cancer extension. NO-GO for a claim of durable control under the baseline model. Nothing reviewed establishes a broadly curative therapy.

**What was executed:** targeted PubMed abstract verification via NCBI E-utilities, aggregate safety arithmetic, a deterministic two-compartment simulation, sensitivity sweeps, and a separate numerical check. **Not executed:** patient-level analyses, new laboratory work, treatment of people or animals, or independent biological replication. The null result concerns the requested cure standard, not the absence of beneficial treatments.

### Reading the labels

Each scientific statement inherits its row ID and labels wherever repeated. **A** = bounded empirical anchor; **H/B** = proposed mechanism, extrapolation or prediction; **M** = computed model result. All design choices, thresholds, resource estimates and GO/HOLD/NO-GO calls are proposals, not observations. The source records are listed in §8. The falsifier for a reported historical number is a corrected publication or failed source-data reconstruction; a new trial can refute generalization, not change what was reported.

**Evidence:** E0 speculation; E1 in silico; E2 in vitro; E3 animal; E4 human observational; E5 randomized trial; E6 independent replication of the same proposition. Nonrandomized intervention studies are explicitly identified and conservatively capped at E4 here, not called randomized or purely observational. Evidence concerns the named claim, not the entire modality.

**Confidence** is subjective, not a fitted posterior, treatment success rate or percent of agents agreeing. 0–20% speculative; 21–40% plausible but weak; 41–60% computational/in-vitro only; 61–80% strong but not independently replicated; 81–95% requires independent human replication; 96–100% reserved for replicated cure-level evidence. As a conservative convention, one randomized program without verified independent replication also stays at or below 80%. No E6 or cure-level score is assigned. For simulated numbers, the score concerns the qualitative hypothesis, not uncertainty in floating-point arithmetic.

## 2. Bottlenecks and ranked mechanisms

### What each proposal must overcome

These are **potential failure modes**, not measured frequencies. Each is a design hypothesis **E0 · 20% · speculative** until tested in the proposed population. The last column describes evidence against that explanation.

| Bottleneck | What could defeat the therapy | Discriminating observation against the explanation |
|---|---|---|
| Immune evasion | Residual tumor is poorly recognized despite apparent target engagement | Recognition markers are preserved in progressing and responding tissue and do not distinguish trajectories |
| Metastasis | A poorly controlled site drives later progression | Site-specific failure disappears under comparable imaging and follow-up |
| Acquired or pre-existing resistance | A small less-sensitive compartment grows after early shrinkage | Absolute resistant burden falls durably with adequate measurement sensitivity |
| Heterogeneity | A single biopsy misses a clinically important population | Independent lesions and regional samples give concordant classifications and outcomes |
| Delivery / bioavailability | Systemic exposure does not imply intratumoral exposure | Target-site measurements are adequate in apparent failures and similar to responders |
| Immune suppression | Immune cells are present but functionally constrained | Functional and spatial evidence shows preserved activity at failing sites |
| Toxicity | Severe, chronic or fatal harm offsets gain | Controlled follow-up excludes the prespecified excess harm and functional loss margins |

**Filter:** reject “element bingo,” indiscriminate killing and ranking by maximal cytotoxicity. Require a defined mechanism, plausible target-site exposure, evidence of tumor versus normal-tissue selectivity, attributable toxicity, a comparator, and practical delivery and measurement. Missing exposure or normal-tissue data are a reason to hold, not a safety finding. No synthesis, molecular design, radioisotope handling or human dosing instructions are part of this proposal.

### Ranked portfolio and evidence table

Rank is the priority for the **next research decision**, not a ranking of therapies for patients. Criteria: direct randomized benchmark, ability to falsify an incremental claim, potential transfer across selected cancers, and a measurable safety constraint. A speculative extension does **not** inherit the evidence level of its clinical anchor. X numbers refer to protocols in §5.

**Why this order?** A1 has an active comparator, mature all-lines survival results and a measurable excess of severe harm. It offers a direct way to ask who benefits from the combination. A2 ranks second because the selection rule still lacks a randomized negative stratum in the confirmatory trial. The separate phase 3 melanoma result strengthens A3 considerably, but the open question there is durability beyond the current follow-up, not whether there was a 24-month recurrence benefit. No ranking compares hazard ratios across unrelated diseases.

| Rank / modality | Bounded anchor: level · confidence · speculative? | Mechanism or new hypothesis: level · confidence · speculative? | What would defeat the extension / current decision |
|---|---|---|---|
| **1. Combination immunotherapy** | **A1 E5 · 80% · no** — all-line dual vs single blockade benefit and excess severe harm in the specified CRC population [1,2] | **H1 E1 · 45% · yes** — complementary immune activity could buy early suppression without durable escape control; **B1 E0 · 18% · yes** — spatial access modifies incremental PFS [3,4] | Reject B1's useful interaction if its upper confidence bound is below +10 percentage points (pp). **GO X1**, not clinical deployment. |
| **2. Biomarker-driven residual disease** | **A2 E5 · 79% · no** — adjuvant atezolizumab improved disease-free survival (DFS) and OS vs placebo in eligible ctDNA-positive bladder cancer after cystectomy [5] | **H2 E0 · 20% · yes** — molecular residual disease identifies greater absolute checkpoint benefit, not just higher recurrence risk | No material treatment-by-status interaction in randomized positives **and** negatives. **GO X2**; no cross-disease rule [7]. |
| **3. Individualized mRNA vaccine** | **A3 E5 · 80% · no** — recurrence-free survival (RFS) signal in resected melanoma, including a separate randomized phase 3 report [8–10] | **H3 E0 · 18% · yes** — a delayed benefit from broader antitumor recognition persists beyond initial follow-up | No sustained RFS gain with all early events counted, or unacceptable added harm. **GO X3**; no OS inference. |
| **4. PD-1 monotherapy** | **A4 E5 · 79% · no** — KEYNOTE-177, first-line MSI-H/dMMR CRC, pembrolizumab vs chemotherapy PFS HR 0.60 (0.45–0.80) [11]. **A4b E4-capped · 70% · no** — nonrandomized non-CRC KEYNOTE-158 response rate 34.3% among 233 participants [12] | **H4 E0 · 18% · yes** — concordant baseline MSI and MMR results enrich for incremental benefit compared with discordant results | No interaction after blinded assay reconciliation and missingness analysis. **GO X4**; do not treat nonconfirmation as discordance. |
| **5. HER2-directed antibody–drug conjugate** | **A5 E5 · 79% · no** — DESTINY-Breast04 overall OS HR 0.64 in previously treated HER2-low advanced breast cancer [13]. **A5b E4-capped · 70% · no** — single-arm PanTumor02 responses in HER2-expressing tumors [14] | **H5 E0 · 17% · yes** — more uniform target expression permits benefit outside breast cancer | No comparative gain in the prespecified histology at comparable expression, or unacceptable lung injury. **HOLD X7** pending controls. |
| **6. Targeted protein degradation** | **A6 E5 · 78% · no** — VERITAC-2 vepdegestrant vs fulvestrant: ESR1-mutant PFS HR 0.58 (0.43–0.78); overall 0.83 (0.69–1.01) [15] | **H6 E0 · 20% · yes** — ER degradation confers larger incremental benefit in ESR1-mutant than wild-type disease | No meaningful mutant-versus-wild-type interaction, or benefit without evidence of target engagement weakens the mechanism. **GO X5**. |
| **7. Imaging-selected radiopharmaceutical** | **A7 E5 · 78% · no** — VISION, PSMA-positive metastatic castration-resistant prostate cancer: addition to standard care, OS HR 0.62 (0.52–0.74) [16] | **H7 E0 · 16% · yes** — low-uptake lesions limit whole-patient benefit despite favorable average uptake | Lesion heterogeneity is only prognostic or the interaction is reversed. **HOLD X8** pending paired scans and outcomes. |
| **8. Metabolic targeting** | **A8 E5 · 78% · no** — INDIGO, residual or recurrent IDH-mutant grade 2 glioma after surgery alone: vorasidenib vs placebo PFS HR 0.39 (0.27–0.56); no comparison with upfront chemoradiotherapy [17] | **H8 E0 · 17% · yes** — delaying progression through mutant IDH inhibition also preserves function | No durable functional advantage under randomized assignment, or excess liver toxicity offsets it. **GO X6** for follow-up only. |
| **9. CAR-T / NK** | **A9 E5 · 77% · no** — second-line lymphoma EFS HR 0.40 (0.31–0.51) in ZUMA-7 vs 1.07 (0.82–1.40) in BELINDA, each against its own control [18,19] | **H9 E0 · 15% · yes** — differences in treatment delivery and event definitions partly explain divergent CAR-T results; **H9b E0 · 10% · yes** — an NK platform might retain activity with less harm | Discordance persists after harmonization; NK needs its own comparative evidence. **GO X9** for CAR-T, **NO-GO** on transfer to NK. |
| **10. AI-designed binders** | **A10 E2 · 52% · no** — experimental binding demonstrated for selected designed proteins; no oncology outcome inferred [20] | **H10 E0 · 12% · yes** — existing scores may rank selective binding in unseen oncology assay archives | The ranking fails after removing training overlap, accounting for assay failures and controlling for batch effects, or fails to separate normal-tissue binding. **HOLD X10**; no molecule development. |

## 3. Why the lead survives review, and where it fails

**A1 — E5 · 80% · not speculative for the reported randomized comparison.** Of the 707 people randomized to the two immunotherapy arms of CheckMate 8HW, 296/354 and 286/353 had central confirmation. In that population, the initial all-lines analysis of PFS by blinded independent review reported a hazard ratio (HR) of **0.62** (95% confidence interval [CI] 0.48–0.81). At 68 months’ median follow-up, the **same trial** reported updated all-lines PFS HR 0.60 and OS HR **0.61** (0.46–0.82). First-line OS vs nivolumab was HR 0.66 (0.44–0.99), P=0.0432, missing the prespecified P=0.006 threshold. These are neither absolute survival gains nor estimates of tumor kill. The initial nivolumab schedules differed between arms. Randomization compared regimens; it did not isolate the CTLA-4 effect at equal PD-1 exposure as the model assumes. [1,2]

**Unresolved source check:** PubMed links [1] to a [Lancet correction, PMID 40023649](https://pubmed.ncbi.nlm.nih.gov/40023649/). The notice has no PubMed abstract and the publisher did not return the full text. The figures here reflect the indexed abstracts. The later report repeats the severe-event counts but cannot resolve what was corrected. Check the notice against the corrected article and recalculate affected results before public release.

**A1 safety:** grade 3–4 treatment-related adverse events occurred in **78/352 (22.16%) vs 50/351 (14.25%)**, not in the centrally confirmed PFS denominators. The calculated unadjusted risk difference is **+7.91 pp** (approximate Newcombe 95% CI **+2.21 to +13.58 pp**). The earlier paper reported two treatment-related deaths vs one. A harm difference and a survival hazard ratio cannot be subtracted. No claim of overall net benefit for a marker-defined subgroup follows.

**Reproduce the aggregate calculation** (not a model input): with `p1=78/352`, `p0=50/351`, compute the two-sided 95% Wilson limits `Li, Ui` for each proportion. For `D=p1−p0`, the lower bound is `D−sqrt((p1−L1)^2+(U0−p0)^2)`; the upper is `D+sqrt((U1−p1)^2+(p0−L0)^2)`. This ignores follow-up and competing risks; request time-stamped event data. Of 707 randomized across these arms, 125 were not counted as centrally confirmed. They cannot all be classified as false positives from the abstract.

**A1m — E3 · 68% · not speculative within the experimental systems; E0 for transfer to the proposed CRC interaction.** Distinct T-cell population changes under the two checkpoint interventions were observed in murine models with human melanoma context [3]. A retrospective CRC study used CD3/CD8 spatial distributions to characterize immune phenotypes in a different setting [4] (**A1s E4 · 63% · not speculative for that observation**). Neither proves that a baseline tissue score predicts the incremental effect of adding CTLA-4 blockade. Lack of reproducible differential immune changes would weaken A1m; failed blinded spatial concordance would undermine the assay premise. A prognostic site effect is a serious rival explanation: a retrospective series associated peritoneal disease with ascites with poorer immunotherapy outcomes [21] (**A1p E4 · 65% · not speculative for the association**; test in a separate adjusted cohort).

**B1 — E0 · 18% · speculative.** Before examining outcomes, define access as the proportion of evaluable tumor regions with intratumoral CD8 signal relative to the invasive margin above a locked technical reference. Derive the reference and a patient-level high/low cut point in a separate, outcome-blinded calibration archive; freeze aggregation across regions and patients. Confirm the continuous-score analysis as a sensitivity check. The proposed direction is larger absolute 24-month PFS benefit at high access. The rival hypothesis is the opposite: a favorable group already does well on monotherapy. Do not relabel either direction as success after unblinding. Do not use post-treatment ctDNA clearance to define baseline strata.

## 4. Executed simulation — E1 only

**M1–M4: E1 · 45% · speculative translation.** All results below are conditional calculations. The 45% score attaches to the qualitative access/escape hypothesis, not to arithmetic accuracy or an individual response. A different independent implementation that fails to reproduce these results refutes the computation; longitudinal data inconsistent with the implied trajectory refute its application.

```bash
python3 sim/simulate.py
python3 -I sim/verify.py
```

[Self-contained model](sim/simulate.py) · [Generated tables, equations, input provenance and all boundaries](sim/results.md) · [Captured stdout](sim/stdout.txt) · [Numerical verification](sim/verify.py)

All numerical model inputs, regime choices and gates are tagged **ASSUMPTION**. There are **zero PUBLISHED_RANGE inputs**. No clinical number was used to fit the model. No packages, network access or random seed are required. Initial total burden is 1; all times and exposures are unitless.

**M1.** Sensitive burden S grows at `g_s` and loses mass to pressure K and conversion `mu`. Escape burden R receives that flow, grows at `g_r` and feels `rho × K`. K is a saturating PD-1 contribution plus a saturating conditional CTLA-4 increment, both attenuated by delivery. A separate systemic harm index does not fall when tumor delivery falls. Greater killing is built in when the increment is positive. The experiment tests sufficiency and failure, **not whether the drugs really interact**. Conversion is not a measured mutation probability.

| Regime at time 60 | PD-1 only total | Dual total | Absolute R, dual | R share, dual | Harm / ceiling | Strict screen |
|---|---:|---:|---:|---:|---:|---|
| Optimistic | 0.604043 | 0.050679 | 0.000959 | 1.89% | 0.3625 / 0.51 | Pass |
| Baseline | 1.140206 | 0.192377 | 0.040404 | 21.00% | 0.3625 / 0.40 | Pass |
| Adverse (“worst” tested regime) | 5.480081 | 3.035518 | 2.131881 | 70.23% | 0.3625 / 0.28 | Fail: burden, dominance and harm |

**M2. Failure boundaries.** A strict pass requires total ≤0.50, dual/mono ≤0.80, resistant share <0.50, less than 20% rebound from an interior nadir and host index ≤cap. The absolute and relative gates are separate. With all other baseline inputs fixed, numerical crossing estimates are:

| Varied axis | Boundary and fail side |
|---|---|
| Tumor delivery | Below **0.525085147**: insufficient absolute suppression at time 60 |
| Conversion `mu` | At **0.002532362**: dominance; above **0.010132317**: burden; at **0.020860808**: rebound |
| Initial escape fraction | At **0.057599486**: dominance |
| Harm ceiling | Below **0.362500000**: reference inputs fail the harm gate |
| Added input on [0,4] | Below **0.293308212**: burden; above **1.415384615**: harm. No passing input found for the adverse regime. These are **not doses**. |
| Time | Dominance at **89.261839323**; nadir at about **108.2223**; 20% rebound at **141.871369404**. At time 120 the rebound was only **2.68%**, despite 79.78% R share. |

Numbers are rounded estimates of model roots, not precise biological thresholds. Bisection brackets were ≤1e−10 wide; a finite scan can miss narrow intervals. At time 180 the baseline total was still 0.207366 but was 1.845286 times the nadir. A response snapshot hides the direction of travel.

**M3. Why an early pass cannot establish durability.** With baseline PD-1 input and delivery fixed, even saturating the added term cannot make `K` exceed 0.142916667. The lower bound on `g_r − rho K` is positive (approximately **+0.001979167**). Initial R is positive and conversion adds to R, so R grows without bound **in this constant-rate, unlimited-growth model**, even if the harm constraint is removed. This is a negative result for the model, not a prediction that patients inevitably relapse.

**What would reverse that result?** At fixed PD-1 input, the maximum pressure permitted by the harm cap is `K_cap`. Both compartments can tend to zero under a constant input only if `g_s − K_cap − mu < 0` and `rho > g_r / K_cap`. These conditions together are sufficient in this model. At baseline the first condition holds, but the second requires **rho > 0.446924112** (rounded), versus the assumed **0.35**. The escape growth rate at the cap is still +0.011277203. By contrast, the time-60 screen at the reference inputs starts to pass near **0.127213485**. These are different questions: short-term response versus eventual decay. The optimistic regime permits decay. In the adverse regime the sensitive compartment also grows at the cap, so changing escape susceptibility alone cannot rescue it. None of these numbers is a clinical cutoff.

**M4. Sensitivity to the decision rule.** Across 243 unweighted combinations of five assumptions per increment, strict passes were 0 with no increment, 66 with half and 56 with the reference increment. Without the resistant-share veto these became 0, 72 and 88. Killing sensitive cells faster can raise the resistant *share* while lowering absolute R. A rule based on share alone can reverse the apparent ranking. Likewise, changing only delivery from 0.38 to 0.95 improves the dual/mono burden ratio from 0.378 to 0.111 but **reduces** the absolute burden difference from 2.325 to 0.584. Neither measure predicts the sign of a clinical PFS interaction. Grid counts are not patient probabilities.

**Checks performed:** 33 comparisons against a separately coded fourth-order Runge–Kutta integrator including equal and near-equal rates; 40 gate transitions checked at two grid resolutions with probes on both sides; all three harm boundaries independently located numerically and the sign of escape growth checked on both sides of each critical susceptibility; byte-identical generated Markdown and stdout on rerun. An initial test wrongly required ≥20% rebound by time 120. It failed. The test was replaced by nadir and derivative identities, without changing the kinetics, gate or time-120 result. This is numerical verification, not biological replication.

**Replace assumptions before translation:** request independently annotated serial lesion volumes and tumor composition to separate pre-existing resistance from conversion; paired tumor exposure, systemic exposure, target engagement and treatment-arm data to identify saturating effects; and timed organ-specific toxicity, functional burden and discontinuation data to replace the host index. A survival HR identifies none of these rates. If the parameters remain nonidentifiable, report bounds or abandon mechanistic inference rather than selecting a favorable fit.

## 5. Ten ranked experiments and protocols

**Proposed resource estimates**, not quotes or observed timelines. T = tractability, C = affordability, S = speed, I = expected decision impact; higher is better, 1–5. Priority = `T+C+S+2I`; ties favor the more direct randomized comparison or clearer stop decision. Time begins after approvals and access. Low = analysis of existing tables/records; medium = new adjudication or archive linkage; high = multiple custodians, complex imaging or long-term linkage. Rank concerns information value, not drug potency. Only the computational part of X1 has run.

| Rank | Test (candidate) | T/C/S/I | Score | Cost · analysis time |
|---|---|---|---:|---|
| X1 | Test access × dual blockade and durability (1) | 4/4/4/5 | 22 | Medium · 6–10 weeks |
| X2 | Separate ctDNA prognosis from treatment interaction (2) | 4/4/3/5 | 21 | Medium · 8–12 weeks |
| X3 | Validate delayed vaccine benefit without survivor bias (3) | 4/4/4/4 | 20 | Medium · 6–10 weeks |
| X4 | Audit MSI/MMR concordance and misclassification (4) | 4/4/3/4 | 19 | Medium · 8–12 weeks |
| X5 | Test mutant versus wild-type ER degradation benefit (6) | 3/4/3/4 | 18 | Medium · 8–12 weeks |
| X6 | Link metabolic targeting to preserved function (8) | 3/3/3/4 | 17 | Medium · 10–16 weeks |
| X7 | Check HER2 heterogeneity and nonbreast transport (5) | 2/2/2/5 | 16 | High · 4–8 months |
| X8 | Compare weakest PSMA lesion with average uptake (7) | 2/2/3/4 | 15 | High · 3–6 months |
| X9 | Harmonize cellular therapy outcomes across trials (9) | 2/2/2/4 | 14 | High · 4–8 months |
| X10 | Blind audit of AI score validity, not molecule design (10) | 3/4/4/1 | 13 | Low · 4–8 weeks |

### Protocol rules for all ten

Use authorized, deidentified archives and existing assays only. Access, specimen coverage and comparator availability have **not** been established. First obtain governance approval and a data dictionary; lock population, index time, exposure definition, primary outcome, missingness rules, analysis code and minimum useful effect before outcomes are unblinded. Use the patient as the primary independent unit, not lesions, slides or repeated visits. Preserve randomized assignment and all early events; report censoring, attrition and missingness by arm. Estimate absolute effects at prespecified horizons with uncertainty; use restricted mean survival time (RMST) when hazards change over time. Death is part of survival composites; for isolated nonfatal outcomes treat it as a competing event. Document severity, attribution, denominator and observation window separately.

**Exposure–response plans** use recorded variation only. Never infer a clinical dose from a simulation. If there is only one assigned dose per arm, a causal dose–response curve is not identified by randomization. Where records permit, describe exposure, target engagement, benefit and harm separately across the observed range, with uncertainty and no extrapolation. Address survival to exposure, treatment interruptions, disease severity and time-varying confounding. No new administration is proposed. Only X1 is the primary program hypothesis; other tests are exploratory and require separate, multiplicity-controlled confirmation. Unless specified otherwise, use two-sided 95% intervals. A wide interval is inconclusive, not a biological failure.

For X1–X9, define a survival gain as the probability of remaining event-free in the intervention arm minus that in its randomized control, using the stated endpoint and horizon (or the analogous difference in RMST). An interaction compares **two such gains**, not two subgroup P values. Rejecting a useful positive interaction does not establish equivalence or prove that either subgroup lacks benefit.

### Three most tractable subproblems

#### X1 — Can a pretreatment marker identify extra benefit rather than favorable prognosis?

1. **Assay and feasibility.** Inventory pretreatment digital slides with validated CD8 annotations, confirmed MSI/MMR status, treatment arm, disease sites, line, baseline burden, independent progression review, survival and safety follow-up. Record the full denominator, reasons for missing tissue and sampling site. Blind two readers to arm and outcome; lock region rules in external calibration data. Use known reference slides, repeat reads and shuffled region labels as controls. Do not silently substitute primary-tumor slides for metastatic tissue. Proposed feasibility gates: ≥80% evaluable per arm, ≤10 pp arm imbalance, continuous-score intraclass correlation ≥0.80. If unavailable, **stop the classifier project**, not the underlying therapy.
2. **Primary analysis.** In the centrally confirmed randomized population define `Δs = P(alive and progression-free at 24 months | dual,s) − P(alive and progression-free at 24 months | mono,s)`. Estimate these probabilities from randomization with Kaplan–Meier curves, using blinded review and following participants regardless of treatment discontinuation. Standardize to a common distribution of randomization strata. Estimate `J = Δhigh − Δlow` with a patient-level stratified bootstrap 95% CI. Include both arms in each marker group. A marker main effect alone fails the predictive test. Reproduce the overall comparison before conditioning on tissue. Within each treatment line, compare complete-case and weighted estimates, then vary the unobserved access distribution among people missing tissue by arm and outcome. If plausible departures erase J, HOLD. Repeat for secondary OS and check robustness to metastatic site, ascites, burden and continuous scores without choosing a favorable subgroup.
3. **Falsification and power.** Proposed useful `J` = +10 pp. Advance to independent validation only if the estimate is ≥10 pp, lower limit >0, and no safety veto. An upper limit <10 pp rejects the useful-effect target; otherwise HOLD if the advance criterion is unmet. With four balanced cells and event-free probabilities of 0.5, a planning approximation gives `SE(J) ≈ 2/√N`. Even all 582 centrally confirmed participants imply a 95% half-width near **16.25 pp**. Detecting 10 pp against zero with 80% power and two-sided 5% alpha would take about **3,140** evaluable participants under those assumptions, before censoring. This is not a powered trial proposal. Treat the initial archive as a feasibility study; do not launch an underpowered confirmatory subgroup test.
4. **Mechanism, exposure and harm.** Fit the two-compartment model only if the archive supports separate estimates of total burden and absolute residual populations. Freeze the fit on development data. In held-out patients compare late absolute burden and rebound timing against fixed-composition, time-varying-effect and zero-increment alternatives. If a simpler model predicts equally well, do not attribute rebound to conversion. Compare recorded exposure with target engagement, not just shrinkage. Audit all grade 3–4 treatment-related events, immune events, treatment-related deaths, discontinuation, persistent injury and function. Use a second institution for blinded remeasurement; require a nonoverlapping randomized cohort with the same comparison for clinical replication. No omission or delayed-addition strategy follows.

#### X2 — Does a positive residual-disease assay identify incremental benefit?

**A2:** Of 761 people enrolled in IMvigor011, 250 eligible participants with detectable circulating tumor DNA (ctDNA) were randomized: 167 to atezolizumab and 83 to placebo. DFS HR was 0.64 (0.47–0.87) and OS HR 0.59 (0.39–0.90). Grade 3–4 adverse events occurred in 28% vs 22% overall and in 7% vs 4% when treatment-related. Persistent negatives were not randomized [5].

**A2b E4 · 70% · not speculative for the exploratory association:** the earlier IMvigor010 trial's 581-person evaluable biomarker analysis reported benefit in positives despite an unsuccessful overall trial [6]. Neither non-significance in negatives nor significance in positives alone proves interaction. **A2c E5 · 76% · not speculative:** DYNAMIC-III in stage III colon cancer did not show an RFS improvement with exploratory escalation in positives; de-escalation in negatives missed noninferiority [7]. Different intervention and cancer, not replication.

- **Protocol/control:** obtain pretreatment post-cystectomy ctDNA results measured at the same baseline landmark in a randomized archive covering both strata. Separate assay failures from never tested and negative. Do not condition on remaining negative in future surveillance. Compare atezolizumab with its contemporaneous control within each stratum from randomization. Do not pool observation and placebo controls by default.
- **Readout/exposure:** primary is the difference of 24-month DFS gains, positive minus negative. Secondary: OS, baseline molecular burden, recorded exposure and immune toxicity. Reproduce the positive comparison separately in IMvigor011. Audit missed scans and censoring reasons by arm. Vary post-dropout hazards to determine what assumptions would erase the observed benefit.
- **Stop/replicate:** without randomization in both strata, the randomized interaction is **not identifiable**. An upper 95% bound <+10 pp rejects the proposed useful interaction. Hold if plausible detection-limit, dropout or missing-specimen assumptions reverse direction. Require a separate randomized both-stratum cohort before any selection claim.

#### X3 — Is the apparent vaccine benefit sustained when early events count?

**A3:** the initial KEYNOTE-942 phase 2b estimate for recurrence or death was HR 0.561 (0.309–1.017). Its five-year descriptive update reported RFS HR 0.510 (0.294–0.887), not independent replication. The updated OS interval includes the null: HR 0.471 (0.165–1.345) [8,9].

A separate phase 3 study randomized 1,137 people with completely resected high-risk stage IIB–IV cutaneous melanoma to intismeran plus pembrolizumab or placebo plus pembrolizumab [10]. At 24.6 months’ median follow-up, 24-month RFS was **82.2% vs 70.0%** (a calculated +12.2 pp), with HR 0.99 (0.66–1.49) before six months and 0.42 (0.30–0.58) after. The timing does not prove delayed immune activation. Grade ≥3 adverse events occurred in 23.6% vs 20.3%. Eight combination-arm participants died from adverse events, five before receiving intismeran. These are not eight vaccine-attributed deaths. Review the full analysis plan, event adjudication and longer-term OS.

- **Protocol/control:** start at randomization and count recurrence or death before vaccine receipt. Recreate 24-month RFS and estimate RMST through 24 months. Use 0–6 and 6–24 months as supporting descriptions, not a survivor-only efficacy comparison. Audit early events and imaging schedules.
- **Readout/exposure:** assess 36-month absolute RFS when adequately mature, distant metastasis and severe immune events. Analyze recorded exposure and timing as time-dependent secondary variables. Do not restrict the primary analysis to completed courses. Distinguish all-cause adverse events from investigator-attributed harm.
- **Stop/replicate:** if follow-up is immature, HOLD. An upper 95% bound below a proposed +5 pp at 36 months rejects the sustained-gain target. A subgroup exception requires a multiplicity-adjusted interaction and adequate subgroup precision, not a nonsignificant subgroup result. Require independent blinded event adjudication and a nonoverlapping cohort with matched stage and control. No inference to another cancer or to cure.

### Seven additional falsification protocols

Each row inherits its corresponding H label in §2. All margins are proposed, not validated. Where the required archive does not exist, stop for infeasibility rather than manufacture a comparator.

| Test | Protocol, comparator and primary readout | Exposure–response and safety | Stop rule and replication |
|---|---|---|---|
| **X4** | Reconcile paired baseline MSI and MMR assays blinded to outcomes in a randomized PD-1 vs chemotherapy archive. Separate true discordance, failed tests and missing material. Compare 24-month PFS gains, concordant minus discordant. | Check recorded PD-1 exposure and immune events by stratum; evaluate harm of misclassification. | Stop if either arm is missing or classifications are unstable. Upper CI <+5 pp rejects the target; claim similarity only if the entire CI is inside a prespecified ±5 pp margin. Repeat with a second laboratory and trial. |
| **X5** | Compare vepdegestrant vs fulvestrant within baseline ESR1-mutant and wild-type groups, not mutant vs the overlapping overall cohort. Primary: mutant minus wild-type difference in 12-month PFS RMST gains. | Link recorded exposure and paired baseline/on-treatment tumor estrogen receptor levels to PFS; an interaction alone cannot prove mediation. Audit severe events and discontinuation. | Upper CI <+1 month rejects useful enrichment. Hold if censoring assumptions change direction. Repeat with independently called mutations and a second randomized dataset. |
| **X6** | In an INDIGO-like archive, compare assigned groups for 24-month survival free of sustained functional deterioration on a validated scale. Count death and retain crossover. Compare blinded progression and cognition as secondary outcomes. | Test recorded exposure vs function and liver injury. Separate metabolite association from mediation. | Stop if missing functional data preclude informative bounds or the upper CI is below +5 pp. Repeat in a second controlled cohort with patient-reported outcomes. |
| **X7** | Lock one nonbreast histology, e.g. endometrial cancer. Use blinded multi-region HER2 scores and randomized antibody–drug conjugate vs active comparator. Primary: 12-month PFS interaction, uniform minus heterogeneous at comparable expression. | Audit exposure, durable response in all randomized participants, duration among responders and lung injury. Breast04 reported drug-related interstitial lung disease or pneumonitis in 12.1%, grade 5 in 0.8% [13]. | No control, inconsistent scoring, or upper interaction CI <+10 pp: do not extend. Repeat in a second cohort of the same histology. |
| **X8** | Two blinded readers score baseline PSMA images. Compare 18-month randomized OS gains without vs with a low-uptake lesion, adjusting for mean uptake, lesion count and burden. Repeat in high-quality scans only. | Use existing dosimetry and outcome records only. Review marrow, kidney, salivary and functional harm. | HOLD if scan quality reverses the effect or there is no predictive value beyond the mean. Reject target if upper interaction CI <+5 pp. Replicate in a second randomized imaging archive. |
| **X9** | Reconstruct 12-month event-free survival (EFS) from randomization under original then harmonized definitions in each trial. Include failures before infusion. Compare six-month progression or death under common assessment rules as a check. | Examine delivery delay and exposure as secondary associations. Audit inflammatory syndromes, neurological injury, infections and deaths. Do not rank products across trials. | If event mapping is impossible, HOLD. If the gap between the trials’ absolute gains persists and uncertainty excludes narrowing, reject the endpoint-definition explanation, not a possible delay effect. Repeat on a third trial. NK requires a separate comparator and safety dataset. |
| **X10** | Freeze an existing scoring system and audit archived measurements in a blinded external test set with no training overlap. Retain assay failures and normal-tissue controls. Compare within-target rank agreement to batch-stratified shuffled labels. | Check consistency across archived concentration strata, nonspecific binding and normal-tissue signals. Bound rank agreement by counting unorderable pairs both ways. Binding is not efficacy or safety. | HOLD if assay limits change the verdict. Stop on leakage, unknown overlap, loss of selectivity or failure to beat the prespecified permutation threshold. Require external-lab replication before accepting the score. No new design or synthesis. |

## 6. Toxicity, feasibility and independent validation gates

1. **Before access:** ethics and data-use approvals, specimen consent where applicable, predefined data minimization, independent clinical and statistical oversight. Do not place identifiers, patient records or protected images in this repository.
2. **Before inference:** register estimands, all inclusion/exclusion decisions, assay version and quality controls; document treatment assignment, withheld measurements, follow-up and protocol deviations. Stop if arm-specific missingness, selection or unclear provenance prevents a credible contrast.
3. **Harm veto:** report absolute serious and fatal events, duration of persistent toxicity, quality of life and discontinuation separately. For X1, a proposed screen requires the *upper* 95% bound on excess grade 3–4 treatment-related harm below +10 pp and no unresolved fatal-event or functional signal before pursuing a marker-driven strategy. The aggregate +13.58 pp upper limit **does not clear that screen**. The screen is not a validated patient threshold, a declaration of clinical unsafety or an instruction to change treatment. Other modalities require independent, prespecified organ-specific margins. A safety board can stop escalation regardless of efficacy.
4. **Replication ladder:** independent extraction and code reproduction → external assay reproducibility → locked validation in nonoverlapping, appropriately controlled data → independent clinical trial and regulatory review only if justified. A second analysis of the same people, correlated model outputs or another indication does not count as E6. Require adjudicated late relapse, long follow-up off treatment where relevant, competing mortality, patient-reported function and late toxicity before even considering a cure endpoint.
5. **Publication:** report failed tests, missing data, negative subgroups, changed assumptions, conflicts, protocol amendments and all prespecified outcomes. No advancement from a favorable simulation to treatment use.

## 7. Risks, limitations and hallucination checks

- This is a targeted evidence review, **not** a systematic review, meta-analysis or claim of novelty. Abstracts were checked directly against NCBI XML records. Full protocols, corrections, individual data, assay access and funding independence require human verification. Where papers use different regimens or inclusion rules, do not combine their hazard ratios.
- A randomized endpoint does not establish a biological mediator. Tissue availability, prior therapy, site composition, time-dependent confounding, treatment discontinuation and surveillance intensity can all distort an interaction. Nonconfirmation, test failure and true discordance must remain distinct.
- These equations have no immune memory, stochastic extinction, finite carrying capacity, metastatic compartments, adaptive dosing, delayed immune toxicity or validated mapping to response, PFS or OS. Positive incremental activity is assumed, not learned. Internal consistency cannot validate the structure.
- **Review coverage:** the original 900 first-pass checks yielded no usable critiques. Their downstream summaries were not counted as corroboration. The structured rerun supplied 793 critiques, 83 focused reviews and 10 cross-topic reviews (886/1,000). The targeted recovery supplied 107 critiques and 7 focused reviews plus 10 separate updates in 125 calls, including one failed attempt followed by a successful retry. Matching role IDs and checking nonempty fields yielded **900 + 90 + 10 = 1,000 filled roles**. This measures returned work, not independent reasoning or evidence. The updates informed the protocols. The melanoma ranking also reflects the later source check [9,10], not an agent vote.
- Audit before public release: resolve every PMID against the journal and trial registry, confirm the prespecified populations, denominator, grade and time point, recalculate the numbers, and verify no source is counted twice. Reject unsupported percentages, extrapolation across cancer types and claims of a proven cure.

## 8. Source register

Primary abstract identifiers below are sufficient to repeat the evidence lookup using NCBI EFetch (`db=pubmed`, `retmode=xml`, comma-separated PMIDs). Study titles are abbreviated. Same-program updates are grouped explicitly.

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

## 9. GitHub publication gate

**Private specialist review only.** The owner authorized sharing this draft in a private repository. Public release, a pull request and merging remain on hold. The PR language below is a template only. Any later publication must be labeled **Research Proposal / Candidate Hypothesis**.

**Questions for the reviewer:** Does the Lancet correction change the figures in §3? Can the proposed tissue score distinguish added treatment benefit from prognosis? Are the safety margin, precision assumptions and replication plan in §§5–6 appropriate? Please do not include any patient identifiers in feedback.

- Branch: `cancer-discovery/2026-12-23`
- Files: `REPORT.md`, `sim/simulate.py`, `sim/results.md`, `sim/stdout.txt`, `sim/verify.py`
- Commit subject: `Research proposal: stress-test dual checkpoint blockade in MSI-H/dMMR colorectal cancer`
- Commit trailer: `Co-Authored-By: Claude Code <noreply@anthropic.com>`
- Draft PR title: **Candidate Cancer Therapy Hypothesis Report — Human Review Required**
- Draft PR body:

```text
This is a research proposal, not a proven cure. Independent replication and expert review required.

Includes a ten-candidate review and an uncalibrated E1 simulation. No patient-level or laboratory validation was performed. Review the numerical checks, source records, toxicity veto and interaction study feasibility before considering publication. Keep this PR in draft pending human approval.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
```

**Merge gate:** named human oncology, biostatistics and safety reviewers must approve the science, verify primary sources and reproduction, and clear privacy and publication checks. A repository maintainer must explicitly authorize any future merge. No automatic merge. Approval to publish a proposal is not approval to conduct a study.

**Not medical advice. No cure is claimed. Human review required.**
