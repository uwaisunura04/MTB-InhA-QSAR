
# Assay-Aware QSAR Modelling of *Mycobacterium tuberculosis* InhA Inhibitors

## 1. Project Overview

This project investigates the application of quantitative structure–activity relationship (QSAR) modelling to inhibitors of enoyl-acyl carrier protein reductase (InhA), an established drug target in *Mycobacterium tuberculosis*.

The study evaluates whether molecular descriptors and Morgan fingerprints can predict biochemical InhA inhibitor potency, with particular attention to model generalisation across structurally distinct chemical scaffolds.

## 2. Research Question

Can molecular representations derived from chemical structures predict InhA inhibitor potency under scaffold-based validation, and how does prediction error relate to the structural similarity between test compounds and the training set?

## 3. Data Source and Curation

Activity records were obtained from ChEMBL version 37.

The primary modelling dataset contains 325 compounds, each represented by one selected exact IC50 measurement.

The curation workflow involved:

1. Extracting InhA activity records (target CHEMBL1849).
2. Restricting the primary dataset to exact IC50 measurements reported in nM.
3. Converting IC50 values to pIC50:

   pIC50 = 9 - log10(IC50 in nM)

4. Excluding records flagged as potential duplicates.
5. Excluding records from assay 902593 following investigation of conflicting measurements.
6. Separating records from explicitly mutant-specific assays.
7. Excluding compounds with multiple remaining wild-type candidate measurements from the primary modelling dataset.

Repeated-measurement records were retained separately for audit and possible future sensitivity analysis.

This conservative selection policy reduces ambiguity associated with repeated measurements but may also exclude compounds from chemical series with multiple reported measurements.

## 4. Molecular Representation

Chemical structures were processed using RDKit.

Two molecular representations were generated:

- **Molecular descriptors:** 174 variable RDKit two-dimensional descriptors, following removal of 26 constant descriptors.
- **Morgan fingerprints:** 2,048-bit fingerprints generated using radius 2 (ECFP4-style).

The processed molecular datasets are available in `data/processed/`.

## 5. Chemical Diversity and Validation

Bemis–Murcko scaffolds were generated to assess structural diversity.

The 325 compounds comprise:

- 139 distinct scaffolds.
- 97 singleton scaffolds.
- 33 scaffolds containing 2–5 compounds.
- 9 scaffolds containing more than 5 compounds.

Scaffold-based partitioning was used to reduce structural leakage between training and test compounds.

Ten repeated scaffold-based splits were generated using `GroupShuffleSplit`, with a target test fraction of 20% of the scaffold groups and random state 42. Because groups contain different numbers of compounds, the realised compound-level test fractions vary across splits.

No scaffold overlap occurred between training and test partitions in any of the ten splits.

## 6. Models Evaluated

The baseline comparison included:

- Random Forest regression.
- Radial basis function Support Vector Regression (SVR).
- Ridge regression.

Each model was evaluated using molecular descriptors and Morgan fingerprints.

A nested scaffold-aware SVR tuning procedure was also implemented using Morgan fingerprints. Five-fold `GroupKFold` validation was performed within each outer training partition, using Bemis–Murcko scaffolds as groups.

Hyperparameter selection was based on mean inner-validation MAE.

The search grid included:

- C: 0.1, 1, 10, 100.
- Gamma: 0.0001, 0.001, 0.01, 0.1.
- Epsilon: 0.05, 0.1, 0.2, 0.3.

## 7. Baseline Model Performance

Mean performance across the ten scaffold-based splits:

| Representation | Model | MAE | RMSE | R² |
|---|---|---:|---:|---:|
| Descriptors | Random Forest | 0.567 ± 0.074 | 0.760 ± 0.095 | 0.599 ± 0.078 |
| Descriptors | SVR | 0.596 ± 0.067 | 0.781 ± 0.082 | 0.578 ± 0.066 |
| Descriptors | Ridge | 0.873 ± 0.299 | 1.802 ± 1.764 | -2.856 ± 7.601 |
| Morgan fingerprints | Random Forest | 0.566 ± 0.073 | 0.792 ± 0.070 | 0.562 ± 0.084 |
| Morgan fingerprints | SVR | 0.563 ± 0.071 | 0.753 ± 0.076 | 0.606 ± 0.074 |
| Morgan fingerprints | Ridge | 0.698 ± 0.080 | 0.924 ± 0.076 | 0.406 ± 0.104 |

The Morgan fingerprint-based SVR achieved the lowest mean MAE and RMSE and the highest mean R² among the baseline configurations. These are descriptive comparisons of mean performance across the ten splits; no statistical significance test was performed.

The descriptor-based Ridge model showed substantial instability associated with an extreme descriptor outlier. A log-transformation sensitivity test on the Ipc descriptor reduced this instability, but Ridge remained less competitive than the leading nonlinear models.

## 8. Nested SVR Tuning

Nested scaffold-aware tuning produced the following outer-test performance:

| Metric | Mean ± SD |
|---|---:|
| MAE | 0.583 ± 0.073 |
| RMSE | 0.788 ± 0.062 |
| R² | 0.568 ± 0.066 |

The tuned procedure did not improve mean outer-test performance relative to the baseline fingerprint SVR:

- Baseline MAE: 0.563 ± 0.071.
- Baseline RMSE: 0.753 ± 0.076.
- Baseline R²: 0.606 ± 0.074.

The tested hyperparameter search therefore provided no performance advantage over the baseline fingerprint-SVR configuration in these repeated scaffold splits. The reported standard deviations describe variation across the ten outer splits and should not be interpreted as confidence intervals.

## 9. Applicability Domain

Applicability-domain analysis used the maximum Tanimoto similarity between each test compound and the compounds in its corresponding training set.

Across 564 test-partition predictions:

- Mean maximum Tanimoto similarity: 0.577.
- Median maximum Tanimoto similarity: 0.571.
- Mean absolute prediction error: 0.562.

The lowest-similarity group (0.0–0.3) showed a mean absolute error of 0.935. However, the relationship between structural similarity and prediction error was non-monotonic.

These findings do not establish a validated similarity threshold for reliable prediction.

The 564 predictions include compounds appearing in more than one test split and should not be interpreted as 564 independent compounds.

## 10. Limitations

- The primary dataset contains 325 compounds, limiting the complexity of models that can be supported reliably.
- Experimental assay protocols and conditions vary across source records.
- Scaffold separation reduces structural leakage but does not eliminate assay-related heterogeneity.
- Some assays occur predominantly in either training or test partitions.
- Excluding compounds with repeated measurements may affect chemical-series representation.
- Applicability-domain findings are descriptive and do not establish a validated prediction threshold.
- Predictions represent computational estimates of biochemical IC50-derived potency. They do not establish whole-cell antimycobacterial activity, cellular target engagement, pharmacokinetics, safety or therapeutic efficacy.
- No experimental validation is claimed in this project.


## Supporting documentation

Additional methodological and scientific documentation is available in `docs/`:

- [Scientific rationale](docs/scientific_rationale.md)
- [Literature review and research gap](docs/literature_review_and_research_gap.md)
- [Methodological defence](docs/methodological_defence.md)
- [Limitations and interpretation](docs/limitations_and_interpretation.md)
- [Data dictionary](docs/data_dictionary.md)
- [Computational environment](docs/computational_environment.md)
- [References](docs/references.md)

## 11. Repository Structure

```text
MTB-InhA-QSAR/
├── data/
│   └── processed/
├── results/
├── scripts/
├── figures/
├── docs/
├── .gitignore
└── README.md
```

The original ChEMBL database is not included because of its size. Processed datasets and modelling outputs are provided separately.

## 12. Reproducibility

The nested SVR tuning script is located at:

`scripts/nested_svr_tuning.py`

Run it from the repository root:

```bash
python3 scripts/nested_svr_tuning.py
```

The script reads the fingerprint dataset and scaffold split assignments from `data/processed/` and writes the tuning results to `results/`.

The original modelling environment used:

- Python 3.8.10.
- RDKit 2019.09.1.
- scikit-learn 0.22.2.post1.

## 13. Project Status

The following stages have been completed:

- ChEMBL activity extraction and curation.
- Molecular structure standardisation.
- Molecular descriptor and fingerprint generation.
- Scaffold diversity analysis.
- Repeated scaffold-based validation.
- Baseline model comparison.
- Nested SVR hyperparameter tuning.
- Applicability-domain analysis.

The repository documents the completed computational workflow and includes the nested SVR tuning script. Scripts for the complete extraction, curation, baseline modelling and applicability-domain analyses are not currently included. Further development should be guided by clearly defined scientific questions and the limitations of the available biochemical dataset.
