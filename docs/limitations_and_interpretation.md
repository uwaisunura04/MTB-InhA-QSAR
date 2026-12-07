# Limitations and interpretation

## 1. Dataset size and composition

The primary dataset contains 325 compounds. This is a modest dataset for machine learning, particularly when molecular fingerprints contain 2,048 binary features and descriptors contain 174 variable features. Model complexity and apparent performance should therefore be interpreted cautiously.

## 2. Assay heterogeneity

The data originate from reported biochemical measurements in ChEMBL. Differences in assay protocols, enzyme constructs, substrate conditions, cofactors, laboratories and measurement practices may contribute to variability. A single selected measurement per compound makes the primary endpoint easier to model but does not eliminate assay heterogeneity.

## 3. Conservative measurement selection

The curation policy excluded potential duplicates, a conflicting assay, mutant-specific measurements and compounds with multiple remaining wild-type candidate measurements. This improves endpoint consistency but may introduce selection effects, including underrepresentation of compounds or chemical series with repeated measurements.

## 4. Scaffold splitting

Scaffold-disjoint splitting reduces direct sharing of Bemis–Murcko scaffolds between training and test sets. It does not guarantee that training and test compounds are dissimilar in all structural respects. The large number of singleton scaffolds also affects the interpretation of scaffold groups.

## 5. Model instability

Descriptor-based Ridge regression showed poor and highly variable performance, including a negative mean R² and large standard deviation. This indicates that the linear model was not robust under the current representation and split design. It should remain visible in comparative reporting.

## 6. Nested tuning

Nested SVR tuning did not improve mean performance over the baseline fingerprint SVR. The result is specific to the selected hyperparameter grid, inner-fold design, training data and outer splits. It does not establish that all forms of hyperparameter optimisation are ineffective.

## 7. Applicability domain

Maximum Tanimoto similarity to the training set is a useful exploratory structural-proximity measure, but it is not a complete measure of prediction reliability. The observed similarity–error relationship is non-monotonic. No universal similarity threshold or calibrated confidence estimate is established.

The 564 applicability-domain rows represent repeated prediction records across outer splits and correspond to 298 unique compounds. They must not be treated as 564 independent chemical entities.

## 8. No experimental validation

The project is computational. It does not report new biochemical measurements, whole-cell antimycobacterial assays, target-engagement experiments, or validation in animal models.

Predicted potency must not be described as demonstrated biological activity.

## 9. Biological interpretation boundary

A compound that inhibits purified InhA may fail to inhibit intact *M. tuberculosis* because of cell-envelope permeability, efflux, metabolism, binding or other biological factors. The current models do not address these processes.

The study does not establish:
- whole-cell antimycobacterial efficacy;
- activity against drug-resistant clinical isolates;
- intracellular target engagement;
- pharmacokinetic or pharmacodynamic suitability;
- toxicity or safety;
- in-vivo efficacy;
- therapeutic potential.

## 10. Reproducibility limitations

The repository does not currently include the original extraction, curation, baseline-training and applicability-domain scripts, and the raw ChEMBL database is not included. These omissions limit independent reconstruction of the complete workflow. They should be addressed before describing the repository as fully reproducible or submitting the work as a fully reproducible computational study.
