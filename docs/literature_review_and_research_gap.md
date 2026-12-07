# Literature review and research-gap assessment

## 1. Scope and positioning

This review focuses on the scientific context needed to position a computational regression study of *Mycobacterium tuberculosis* InhA inhibitors. It distinguishes established background from the specific design and results of the present project. The literature discussed here establishes that InhA inhibitor QSAR and machine-learning studies already exist. The project must therefore avoid claiming to be the first application of machine learning or QSAR to InhA.

## 2. InhA as an antitubercular target

InhA is an enoyl-acyl carrier protein reductase involved in the FAS-II pathway and mycolic-acid biosynthesis. Its pharmacological relevance is established by the mechanism of isoniazid, which requires activation by KatG and subsequently inhibits InhA through an activated drug–NAD complex. Direct InhA inhibitors have consequently been investigated as an alternative strategy that does not depend on KatG-mediated prodrug activation.

The target is part of a wider tuberculosis drug-discovery landscape. DprE1, KasA, KatG and PknB represent biologically distinct targets under investigation. This project does not compare target quality or validate InhA against these alternatives. It addresses the narrower computational question of predicting potency for compounds with reported InhA biochemical measurements.

## 3. Existing InhA machine-learning and QSAR work

### 3.1 Wangchuk et al. (2026)

Wangchuk and colleagues reported an integrated machine-learning, QSAR and structure-based workflow for identifying mushroom-derived compounds targeting InhA. The publication describes a ChEMBL-derived inhibitor dataset, multiple fingerprint representations, feature selection and classification modelling, followed by natural-product screening and structure-based analyses. The reported best-performing approach used an RF-SVM-RFE strategy.

This work is directly relevant because it applies machine learning to ChEMBL-derived InhA inhibitor data. Its central modelling task is classification, whereas the present project treats pIC50 as a continuous regression endpoint. The existence of this study rules out a broad novelty claim such as “the first machine-learning model for InhA inhibitors.”

### 3.2 Anthony et al. (2026)

Anthony and colleagues reported an InhA inhibitor screening workflow combining structural bioinformatics and machine learning, including a Chemprop/message-passing neural network approach and natural-product screening. The publication describes classification of compounds using pChEMBL-based activity categories and subsequent structure-based prioritisation.

This study is also directly relevant. It demonstrates that graph-based deep learning and classification approaches have been applied to InhA inhibitor screening. The present project differs in its continuous IC50-derived pIC50 regression endpoint and its focus on repeated scaffold-disjoint evaluation, comparison of RDKit descriptors and Morgan fingerprints, nested SVR tuning, and exploratory similarity–error analysis.

### 3.3 Interpretation of the comparison

The studies above establish that InhA-focused computational screening is an active research area. Differences in endpoint definition, curation, representation, validation and intended use matter when comparing model performance. Classification accuracy or ROC-AUC cannot be directly compared with regression MAE, RMSE or R-squared. Dataset size alone is also insufficient to establish that one model is more reliable than another; the final sample, assay composition, split design and leakage controls must be examined.

## 4. Methodological foundations

### 4.1 Molecular representations

Rogers and Hahn introduced extended-connectivity fingerprints as circular molecular representations. Morgan fingerprints provide fixed-length encodings of atom-centred environments. RDKit molecular descriptors provide numerical summaries of molecular properties and topology. Comparing these representations is useful because they encode different types of chemical information.

### 4.2 Model families

Random Forest, support vector regression and Ridge regression represent distinct modelling assumptions: nonlinear tree ensembles, kernel-based nonlinear regression, and regularised linear regression. Their relative performance is dataset-dependent. The project therefore evaluates them empirically rather than presuming that a particular algorithm is universally optimal.

### 4.3 Validation and applicability domain

QSAR model assessment requires attention to endpoint definition, algorithm specification, validation, performance measures and applicability domain. Scaffold-disjoint evaluation is intended to reduce analogue leakage, but scaffold splitting is not a complete measure of chemical novelty. Maximum Tanimoto similarity to the training set is used here as an exploratory structural-proximity measure, not as a validated reliability threshold.

## 5. Project-specific research gap and contribution

The defensible contribution is narrower than “new InhA QSAR” or “first machine-learning model for InhA.” The project combines:

1. A documented ChEMBL v37 curation procedure for exact IC50 measurements against target CHEMBL1849.
2. A continuous potency-regression endpoint, pIC50, rather than a binary activity classification.
3. A comparison of 174 variable RDKit descriptors and 2,048-bit Morgan fingerprints.
4. Evaluation of Random Forest, RBF-SVR and Ridge regression across ten repeated scaffold-disjoint splits.
5. Nested scaffold-aware SVR tuning, with hyperparameter selection restricted to the outer training partition.
6. Exploratory analysis of maximum training-set Tanimoto similarity against prediction error.

This combination supports a focused contribution: an assay-aware evaluation of how alternative molecular representations and regression models predict biochemical InhA inhibitor potency under scaffold-disjoint validation, together with an assessment of whether nested tuning improves performance and how structural proximity relates to error.

This is a proposed positioning, not proof of uniqueness. A systematic review of the full literature and supplementary information is required before asserting that no previous study has used the same combination of curation rules, regression endpoint and validation design.

## 6. Questions requiring further verification before manuscript submission

- Obtain and archive the full text and supplementary files of the directly relevant 2026 InhA studies.
- Compare their exact ChEMBL target identifiers, assay filters, activity endpoints, duplicate handling and final compound counts.
- Determine whether any prior InhA regression study has used repeated scaffold-disjoint validation.
- Verify whether prior studies have reported nested scaffold-aware hyperparameter tuning and similarity-conditioned error analysis.
- Check whether the project's assay-level curation decisions can be independently reproduced from ChEMBL v37.
- Confirm the exact bibliographic metadata and publication status of every cited paper at the time of submission.

## 7. Suggested central research question

Can molecular descriptors and Morgan fingerprints predict experimentally measured InhA inhibitor potency under scaffold-disjoint validation, and how does structural similarity to the training set relate to prediction error?
