# Methodological defence

This document records the rationale for the principal design decisions and identifies the limits of each decision.

## 1. Target and endpoint

**Question:** Why model InhA inhibitor potency?

**Defence:** InhA is a biochemically and pharmacologically established tuberculosis drug target involved in mycolic-acid biosynthesis. ChEMBL contains reported inhibitor measurements that permit a structure–potency modelling exercise.

**Boundary:** The target selection does not imply that InhA is the only important tuberculosis target or that biochemical inhibition predicts whole-cell activity.

**Endpoint:** Exact IC50 values in nM were transformed using:

\[
pIC_{50}=9-\log_{10}(IC_{50}\text{ in nM})
\]

The transformation expresses potency on a logarithmic scale. A one-unit increase in pIC50 corresponds to a tenfold lower IC50.

## 2. Dataset curation

The primary modelling dataset contains 325 compounds, with one selected exact IC50 measurement per compound. The data were obtained from ChEMBL v37 for target CHEMBL1849.

The curation procedure excluded potential duplicates, assay 902593 following investigation of conflicting measurements, mutant-specific assays, and compounds with multiple remaining wild-type candidate measurements. Repeated measurements were retained separately for audit/sensitivity analysis.

The conservative selection policy reduces ambiguity in the primary modelling endpoint. It may also reduce sample size and underrepresent chemical series with multiple measurements. The manuscript should describe the precise selection rules and report excluded-record counts from the audit tables rather than treating the final dataset as an unbiased representation of all InhA chemistry.

## 3. Molecular standardisation and representations

The processed dataset includes 174 variable RDKit descriptors after removal of 26 constant descriptors, and 2,048-bit Morgan fingerprints with radius 2.

Descriptors and fingerprints were compared because they encode different molecular information. Descriptor values represent numerical molecular properties; Morgan fingerprints encode local circular atom environments. The study does not assume that one representation is inherently superior.

The exact RDKit version and molecular standardisation procedure should be reported. The recorded original environment was Python 3.8.10, RDKit 2019.09.1 and scikit-learn 0.22.2.post1. If the current figure-generation environment uses different package versions, distinguish it from the environment used to generate the original modelling results.

## 4. Models

- Random Forest: nonlinear ensemble baseline.
- RBF-SVR: kernel-based nonlinear regression model.
- Ridge: L2-regularised linear baseline.

These models offer different inductive biases. Their performance is compared empirically. The descriptor Ridge instability is a result to report, not a reason to omit the model retrospectively.

## 5. Outer validation

Ten repeated scaffold-based splits were generated using GroupShuffleSplit with a target test fraction of 20% and random_state 42. Bemis–Murcko scaffolds were used as groups. Integrity checks found no train/test scaffold overlap and no train/test compound-ID overlap in the recorded splits.

Actual test-set sizes vary across splits because groups, rather than individual compounds, are allocated. The reported split sizes range from 35 to 78 test compounds.

The interpretation is performance on held-out scaffolds under the chosen splitting procedure. It is not proof of performance on every novel chemical series or an external prospective dataset.

## 6. Baseline model evaluation

The baseline results file contains 60 records: six combinations of representation and model across ten splits. Metrics are MAE, RMSE and R-squared.

Mean ± standard deviation reported in the project summary:

| Representation | Model | MAE | RMSE | R² |
|---|---|---:|---:|---:|
| Descriptors | Random Forest | 0.567 ± 0.074 | 0.760 ± 0.095 | 0.599 ± 0.078 |
| Descriptors | SVR | 0.596 ± 0.067 | 0.781 ± 0.082 | 0.578 ± 0.066 |
| Descriptors | Ridge | 0.873 ± 0.299 | 1.802 ± 1.764 | −2.856 ± 7.601 |
| Fingerprints | Random Forest | 0.566 ± 0.073 | 0.792 ± 0.070 | 0.562 ± 0.084 |
| Fingerprints | SVR | 0.563 ± 0.071 | 0.753 ± 0.076 | 0.606 ± 0.074 |
| Fingerprints | Ridge | 0.698 ± 0.080 | 0.924 ± 0.076 | 0.406 ± 0.104 |

The project summary reports standard deviations using the sample standard deviation convention (ddof=1). The figure-generation script uses pandas' default sample standard deviation, and the nested SVR script explicitly calculates the sample standard deviation using the n−1 denominator. The same convention should be retained in any manuscript tables and figures derived from these results.

The fingerprint SVR has the best mean baseline metrics in the reported table. Its MAE is close to fingerprint Random Forest, so the difference should not be described as statistically significant without a paired analysis.

## 7. Nested SVR tuning

The nested procedure uses five-fold GroupKFold within each outer training partition. Inner validation selects parameters by MAE. The grid contains 64 combinations:

- C: 0.1, 1, 10, 100
- gamma: 0.0001, 0.001, 0.01, 0.1
- epsilon: 0.05, 0.1, 0.2, 0.3

The outer test partition is not used for parameter selection.

The nested results reported by the script are MAE 0.583 ± 0.073, RMSE 0.788 ± 0.062 and R² 0.568 ± 0.066. The standard deviations are sample standard deviations calculated across the ten outer splits. Nested tuning did not outperform the baseline fingerprint SVR on the reported mean metrics.

This is a valid negative result. It should not be framed as proof that tuning is generally ineffective; it means the specified grid and nested procedure did not improve this dataset's baseline result.

## 8. Applicability-domain analysis

For each test prediction, the maximum Tanimoto similarity between its Morgan fingerprint and the fingerprints in the corresponding training partition was calculated. The results file contains 564 prediction records and 298 unique compounds.

Reported descriptive statistics include mean maximum similarity of 0.577 and mean absolute error of 0.562. The lowest similarity bin (0.0–0.3) has reported MAE 0.935, while the overall relationship is non-monotonic.

The 564 rows are repeated test-prediction records across splits, not 564 independent molecules. A compound may appear in more than one test partition. Any inferential analysis must account for this repeated structure. No validated similarity threshold has been established.

## 9. Reproducibility and missing workflow components

The repository currently contains processed datasets, result CSVs, `scripts/nested_svr_tuning.py` and the generated figure script. The original extraction, curation, baseline-training and applicability-domain analysis scripts are not currently present in the recorded repository inventory. The README must state this limitation clearly.

The raw ChEMBL database is not included. A reproducible release should provide source-query details, data-version information, curation rules, software versions and scripts where available. Do not describe a workflow as fully reproducible until the missing scripts or equivalent executable records are supplied.

## 10. Interpretation boundary

The project estimates biochemical InhA inhibitor potency. It does not establish whole-cell antimycobacterial activity, target engagement in live bacteria, clinical-isolate activity, pharmacokinetics, toxicity, in-vivo efficacy or therapeutic value.
