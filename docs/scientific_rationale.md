# Scientific rationale

## Project

**Assay-Aware QSAR Modelling of *Mycobacterium tuberculosis* InhA Inhibitors: Comparative Molecular Representations, Scaffold-Based Validation and Applicability-Domain Analysis**

## 1. Biological rationale: tuberculosis and InhA

Tuberculosis is caused by members of the *Mycobacterium tuberculosis* complex. The mycobacterial cell envelope contains a lipid-rich outer structure whose integrity depends in part on mycolic-acid biosynthesis. InhA (enoyl-acyl carrier protein reductase) is an NADH-dependent enzyme in the type II fatty-acid synthesis pathway (FAS-II). It catalyses reduction of trans-2-enoyl-acyl carrier protein intermediates and contributes to the biosynthesis of mycolic-acid precursors.

InhA is a well-established antitubercular drug-discovery target. Isoniazid is a prodrug activated by the mycobacterial catalase-peroxidase KatG; its activated species forms an inhibitory complex with NAD and inhibits InhA. Direct InhA inhibitors are of interest because they may inhibit the enzyme without requiring KatG-mediated activation. This does not mean that direct inhibition automatically overcomes all forms of isoniazid resistance or guarantees whole-cell activity.

InhA is not the only validated or investigated tuberculosis target. DprE1 participates in arabinogalactan biosynthesis; KasA participates in fatty-acid elongation; KatG activates isoniazid; and PknB is involved in cellular signalling and growth. The present project selects InhA because of its established biochemical and pharmacological relevance and the availability of curated inhibitor measurements. It does not establish that InhA is superior to these alternative targets.

## 2. Why QSAR?

Quantitative structure–activity relationship (QSAR) modelling examines whether molecular structure, represented computationally, is associated with a measured endpoint. Here, the endpoint is biochemical InhA inhibitor potency expressed as pIC50.

For IC50 values expressed in nanomolar units:

\[
pIC_{50}=9-\log_{10}(IC_{50}\text{ in nM})
\]

The logarithmic transformation places potency on a scale where a one-unit increase corresponds to a tenfold decrease in IC50. A regression model can therefore learn associations between molecular representations and continuous potency values.

QSAR is used here as a computational modelling and prioritisation method. It does not replace biochemical experiments and does not demonstrate that a predicted compound inhibits InhA in a living bacterium.

## 3. Why compare molecular descriptors and Morgan fingerprints?

The project compares two complementary molecular representations.

### 3.1 RDKit molecular descriptors

The processed dataset contains 174 variable RDKit molecular descriptors after removal of 26 constant descriptors. Descriptors encode numerical properties of molecules, including physicochemical, topological and structural characteristics. Their potential advantage is that many features have a direct chemical interpretation. Their limitation is that a fixed descriptor set may not encode every local structural motif relevant to binding.

### 3.2 Morgan fingerprints

The project uses 2,048-bit Morgan fingerprints with radius 2, an ECFP4-style circular representation. Morgan fingerprints encode atom-centred local environments and their connectivity into a fixed-length bit vector. They provide a representation of local structural patterns that differs from the global and numerical information captured by many molecular descriptors.

The comparison is not premised on one representation being universally superior. It tests whether the available data contain more useful predictive signal in global descriptor values or local structural-environment features.

## 4. Why Random Forest, SVR and Ridge regression?

Three model families were selected to provide different modelling assumptions.

- **Random Forest (RF):** an ensemble of decision trees that can represent nonlinear relationships and feature interactions without requiring a linear response assumption.
- **Support Vector Regression (SVR) with an RBF kernel:** a kernel method capable of modelling nonlinear relationships through a similarity function in feature space.
- **Ridge regression:** a linear regression model with L2 regularisation. It provides a regularised linear reference against which nonlinear models can be compared.

The comparison is empirical. No algorithm is assumed to be best in advance.

## 5. Why scaffold-based validation?

A random molecular split can distribute close analogues across training and test sets. This can make a model appear more predictive when the test compounds are chemically similar to compounds already observed during training.

The project uses Bemis–Murcko scaffolds to group compounds and repeated scaffold-disjoint train/test partitions to reduce this form of analogue leakage. The processed dataset contains 325 compounds and 139 distinct Bemis–Murcko scaffolds: 97 singleton scaffolds, 33 scaffolds represented by 2–5 compounds, and 9 scaffolds represented by more than 5 compounds.

Ten repeated scaffold-based splits were generated. The validation estimates performance on held-out scaffolds under this particular splitting procedure. Scaffold disjointness does not guarantee complete chemical dissimilarity, eliminate assay heterogeneity, or establish performance on every region of chemical space.

## 6. Why nested hyperparameter tuning?

Hyperparameter selection and final performance estimation should be separated. The nested procedure uses five-fold GroupKFold validation within each outer training partition to select SVR hyperparameters by MAE. The held-out outer test partition is then used to evaluate the selected model.

The search grid contains 64 combinations: four values each for C, gamma and epsilon. This approach reduces the risk of reporting an optimistically biased estimate caused by tuning directly against the outer test data.

## 7. Applicability-domain analysis

The project estimates, for each test prediction, the maximum Tanimoto similarity between that compound's Morgan fingerprint and the fingerprints of compounds in the corresponding training partition. This is used as an exploratory measure of structural proximity to the training chemistry.

The analysis is descriptive. No universal or validated similarity threshold is assumed. Similarity alone is not expected to explain all prediction errors, and a high fingerprint similarity does not guarantee accurate prediction.

## 8. Scope of inference

The model predicts biochemical InhA inhibitor potency based on curated IC50 measurements. It does not establish whole-cell antimycobacterial activity, intracellular target engagement, activity against clinical isolates, pharmacokinetics, toxicity, in-vivo efficacy or therapeutic potential. These questions require separate experimental evidence.
