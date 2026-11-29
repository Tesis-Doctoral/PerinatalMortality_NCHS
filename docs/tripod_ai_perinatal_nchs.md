# Stage S11 — TRIPOD+AI checklist: perinatal mortality model NCHS (M5)

Spanish version: [`tripod_ai_perinatal_nchs_es.md`](tripod_ai_perinatal_nchs_es.md). Checklist of TRIPOD+AI (Collins et al., BMJ 2024;385:e078378), item by item, with **where** each item is reported for model M5 (perinatal death: fetal death at 22 weeks or more or early neonatal death, antenatal prediction, NCHS files 2016–2023).

The study **develops** the model (D: development 2016–2021, internal validation) and **evaluates** it (E: temporal test 2022–2023, same source). M5 went through version 1, return R4 (28 weeks or more), version 2, new learners, version 2b and the check of gate G2 on the imputation, and was closed as **insufficient signal** (clean AUROC 0.724, mean of three repetitions of the cross-validation). The items about the use of the model are answered with that in mind. The item texts are summarized; the exact wording is in the official checklist.

**Status:** ✅ reported in the repository · 📝 to be written in the monograph or the article (the content exists) · ⚠️ gap: something must be added · — not applicable (with the reason).

Abbreviations: **OC** = outcome card [`outcome_card_perinatal_nchs.md`](outcome_card_perinatal_nchs.md); **DS** = data source [`data_source_nchs.md`](data_source_nchs.md); **CA** = count audit [`../count_audit.md`](../count_audit.md); **PT** = predictor table [`../predictor_table.md`](../predictor_table.md); **S10** = [`e10_action_perinatal.md`](e10_action_perinatal.md); **NB0x** = `notebooks/0x_*.ipynb`; **OUT0x** = `data/outputs_0x_*.txt`; **FW** = framework ([StagedFramework_ClinicalPrediction](https://github.com/Tesis-Doctoral/StagedFramework_ClinicalPrediction)).

## Title and abstract

| Item | D/E | Content | Where | Status |
|---|---|---|---|---|
| 1 | D;E | Development and evaluation of a multivariable model, population, outcome | Monograph chapter 9: "antenatal prediction of perinatal mortality with vital statistics" | 📝 |
| 2 | D;E | Abstract following TRIPOD+AI for abstracts | Monograph | 📝 |

## Introduction

| Item | D/E | Content | Where | Status |
|---|---|---|---|---|
| 3a | D;E | Healthcare context and rationale; existing models | OC §1 (WHO and ICD-10 definition, two components); literature in the monograph | 📝 |
| 3b | D;E | Target population, place in the care pathway, intended users | OC §1–§3 (pregnancies of 22 weeks or more; antenatal prediction point, option A, decision D2); S10 §1 (no individual use) | ✅ |
| 3c | D;E | Known health inequalities between groups | Monograph (perinatal mortality by race and Hispanic origin); S10 §3 (population risk factors) | 📝 |
| 4 | D;E | Objectives: develop, evaluate or both | README; OC §1 | ✅ |

## Methods

| Item | D/E | Content | Where | Status |
|---|---|---|---|---|
| 5a | D;E | Data sources for development and evaluation, representativeness | DS §1–§4; README (data): NCHS public-use linked birth/infant death files (cohort version) and fetal death files (decision D1); all US products of 22 weeks or more; same source in both periods | ✅ |
| 5b | D;E | Dates of the data | OC §2–§3: delivery years 2016–2021 (development) and 2022–2023 (test) | ✅ |
| 6a | D;E | Setting, number and location of centres | The whole US population; the public-use files carry no geography or hospital (DS §4–§5) | ✅ |
| 6b | D;E | Eligibility criteria | OC §2 and §3b: US-resident mothers, 22–47 weeks; OUT01 (products per year) | ✅ |
| 6c | D;E | Treatments received and how they were handled | Only antenatal information enters (OC §3, option A); nothing recorded at delivery or later | ✅ |
| 7 | D;E | Data preparation and quality control, similarity between groups | Data adapter (NB01); CA and gate G1 (NB02); % unknown by component (OUT01) | ✅ |
| 8a | D;E | Outcome, horizon, how and when assessed | OC §1–§2: fetal death at 22 weeks or more from the fetal death report, or death of a live birth on days 0 to 6 from the linked file; edited obstetric gestational age (D5) | ✅ |
| 8b | D;E | Subjective assessment of the outcome | — Deaths are recorded on legal certificates | — |
| 8c | D;E | Blinding of outcome assessment | — The certificates are completed without the model | — |
| 9a | D | Initial choice of predictors and pre-selection | OC §3b–§4 (decisions D3 to D5: unknown is missing; no variables that depend on the length of pregnancy); OC §9 (R4) and §10 (version 2, D4 revised); NB09 (version 2b); never by their association with the outcome | ✅ |
| 9b | D;E | Definition of each predictor, how and when measured | PT; OC §4 (24 parameters of version 1); NB07 and NB09 (versions 2 and 2b) | ✅ |
| 9c | D;E | Subjective assessment of predictors | — All predictors are facts recorded on the certificate | — |
| 10 | D;E | Sample size, development and evaluation | Gate G3 in NB03 (Riley et al.; 37,147 products required against 22.7 million; 6,211 events per parameter) and its repetition in NB06, NB07 and NB09; OUT03 | ✅ |
| 11 | D;E | Missing data | OC §3b (D3: unknown as missing, imputation inside training, no indicators); NB03 (AUROC of the number of unknowns, 0.639); NB10 (gate G2 on the imputation: the median reveals the form; final model with random draw of observed values) | ✅ |
| 12a | D | Use of the data: partitions, no leakage | NB04: 80/20 split for the preliminary run; NB05: 3 × 5 cross-validation and temporal split by year; gate G2 (NB03, NB10) | ✅ |
| 12b | D | Handling of predictors | Adapter (NB01: reference levels, grouped categories); splines of age and BMI in the logistic regression of NB08 | ✅ |
| 12c | D | Model type, building steps, hyperparameters, internal validation | NB04 (random search of 20 combinations per learner, primary-learner rule, stacked ensemble as comparison); NB05 (3 × 5 cross-validation with Platt recalibration inside training); NB08 (new learners: logistic regression with splines, EBM, MLP, CatBoost) | ✅ |
| 12d | D;E | Heterogeneity across clusters | The files carry no hospital or geography; heterogeneity over time only through the temporal test | ✅ |
| 12e | D;E | Performance measures and model comparison | NB05 to NB10: AUROC, AUPRC, Brier, calibration slope and intercept, O/E, ECE, decision curve and confusion matrix in the top 10% and 5% (accuracy, sensitivity, specificity, PPV and NPV); paired differences with bootstrap CIs | ✅ |
| 12f | E | Model updating after evaluation | No updating: each version was fitted once on 2016–2021 | ✅ |
| 12g | E | How predictions were calculated in the evaluation | Code of NB05, NB06, NB07 and NB09 (temporal validation) | ✅ |
| 13 | D;E | Methods for class imbalance | Case-control sample (all events + 2% of non-events) with weights and Platt recalibration (NB04, NB05) | ✅ |
| 14 | D;E | Fairness approach | Not analysed by subgroup: the model has no recommended use (S10 §1). State it | 📝 |
| 15 | D | Model output, thresholds and how they were chosen | Probability of perinatal death; no operating threshold is recommended (S10 §1); the sensitivity–specificity balance point (NB10) and the decision-curve thresholds are descriptive only | ✅ |
| 16 | D;E | Differences between development and evaluation data | Same source, definitions and predictors; only the delivery years change. Comparison of the 35 variables of version 2b between development and temporal test with the standardized difference: only smoking differs relevantly (before pregnancy, during pregnancy and first-trimester cigarettes, \|d\| ≥ 0.10); [`../scripts/tripod_flow_and_periods.py`](../scripts/tripod_flow_and_periods.py) → `data/outputs_tripod_flow_periods.txt` and `figures/tripod_flow.png` | ✅ |
| 17 | D;E | Ethics approval and consent | [`ethics_statement_perinatal_nchs.md`](ethics_statement_perinatal_nchs.md): public de-identified data under the NCHS conditions of use; not human subjects research (45 CFR 46.102); research without risk (Colombian Resolution 8430 of 1993, art. 11); consent not applicable | ✅ |

## Open science

| Item | D/E | Content | Where | Status |
|---|---|---|---|---|
| 18a | D;E | Funding | Monograph | 📝 |
| 18b | D;E | Conflicts of interest | Monograph | 📝 |
| 18c | D;E | Protocol and deviations | FW + OC §3, §3b, §9 and §10 (decisions D1 to D5, return R4, version 2); NB09 and NB10 (version 2b and the imputation decision rule fixed before running) | ✅ |
| 18d | D;E | Registration | Not registered; state it | 📝 |
| 18e | D;E | Data availability | NCHS public-use files, not redistributed (README, OC §7, DS §5) | ✅ |
| 18f | D;E | Code availability, software and versions | GitHub (Tesis-Doctoral/PerinatalMortality_NCHS); `requirements.txt` with the exact versions of the environment that ran the notebooks (Python 3.11.9; numpy 2.4.6, pandas 3.1.1, scikit-learn 1.9.1, xgboost 3.2.0, catboost 1.2.10, interpret 0.7.8) | ✅ |
| 19 | D;E | Patient and public involvement | None; state it | 📝 |

## Results

| Item | D/E | Content | Where | Status |
|---|---|---|---|---|
| 20a | D;E | Flow of participants, with and without the outcome | Flow diagram by period, from the records of the NCHS files to the population, the complete records and the model sample (products, fetal deaths and early neonatal deaths); [`../scripts/tripod_flow_and_periods.py`](../scripts/tripod_flow_and_periods.py) → `data/outputs_tripod_flow_periods.txt` and `figures/tripod_flow.png` | ✅ |
| 20b | D;E | Characteristics of the data, predictors, missing values | Distribution of the outcome and the 35 variables of version 2b by period, with the % unknown of each (`data/outputs_tripod_flow_periods.txt`) | ✅ |
| 20c | E | Development vs evaluation distributions | Development vs temporal test: means or percentages and standardized difference of each variable (`data/outputs_tripod_flow_periods.txt`) | ✅ |
| 21 | D;E | Participants and events in each analysis | OUT03 to OUT10: samples, preliminary run, each version, each sensitivity analysis with its events | ✅ |
| 22 | D | Full model specification | Code and hyperparameters of every learner (OUT04, OUT07, OUT08, OUT09). The fitted model is not published: it has insufficient signal and no recommended use (S10 §1) | ✅ |
| 23a | D;E | Performance with CIs, subgroups, plots | OUT05 to OUT10 (CI of every metric); figures `figures/0x_*_es.png` (ROC of each learner, version and population; ROC, classification report and confusion matrix of the final model in NB10); sensitivity analyses by component instead of subgroups | ✅ |
| 23b | D;E | Heterogeneity across groups | Only the temporal test; each outcome component separately (NB05, NB10) | ✅ |
| 24 | E | Results of model updating | — No updating | — |

## Discussion and use

| Item | D/E | Content | Where | Status |
|---|---|---|---|---|
| 25 | D;E | Overall interpretation | S10 §1–§2 (no individual use; quality of the fetal death report as the main finding); monograph chapter 9 | 📝 |
| 26 | D;E | Limitations | S10 §5 | ✅ |
| 27a | D | Poor-quality or missing input data in use | — No use is recommended; the difference in unknowns between forms is the main finding (S10 §2) | — |
| 27b | D | User interaction and expertise | — No use is recommended | — |
| 27c | D;E | Future research | S10 §4 (what would be needed to reach prediction) | ✅ |

## Gaps

No repository gaps remain: the pinned versions (18f) and the flow diagram with the period comparison (16, 20a–20c) were added. What is missing are texts of the monograph (📝).


*Confidential: internal use of the research project.*
