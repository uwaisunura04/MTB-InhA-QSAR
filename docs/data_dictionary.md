# Data dictionary

This document describes the processed CSV files currently reported in `data/processed/` for the *Mycobacterium tuberculosis* InhA QSAR project. Column counts and names below were transcribed from the repository's CSV-header inspection report. Definitions are based on the column names and the documented project workflow; where a field's exact operational definition is not recoverable from the schema alone, that limitation is stated rather than inferred.

## Dataset-wide conventions

- `molecule_chembl_id` is the ChEMBL molecule identifier used to link compound-level records across files.
- `assay_id`, `assay_chembl_id`, and `assay_document_id` identify assay records or their associated ChEMBL records. They are not interchangeable identifiers.
- `standard_value` is the reported activity value; its unit is specified separately by `standard_units` in the activity tables. In the curated modelling dataset, the selected endpoint is exact IC50 in nM.
- `pIC50` is the negative base-10 logarithm of molar IC50. For IC50 expressed in nM, the conversion used in this project is `pIC50 = 9 - log10(IC50 in nM)`.
- `canonical_smiles`, `original_smiles`, and `standardized_smiles` are molecular string representations. The standardized representation reflects the structure-standardisation stage recorded in the project.
- `scaffold_smiles` records the Bemis–Murcko scaffold representation used for scaffold grouping and split construction.
- Morgan fingerprint columns are named `Morgan_0` through `Morgan_2047`. They represent the 2,048 fingerprint positions in the stored representation. The project describes the fingerprint as radius 2 (ECFP4-style); the exact RDKit generation parameters should be checked against the original descriptor-generation code before claiming further settings such as chirality or bond-type handling.

## File inventory

| File | Columns | Purpose / contents |
|---|---:|---|
| `target_ic50_nM_raw.csv` | 22 | Raw target activity records with IC50-related activity metadata and canonical SMILES, before the final `pIC50` field is added. |
| `assay_level_review.csv` | 15 | Assay-level summary fields used to inspect assay type, organism, strain, record counts, compound counts and reported endpoints. |
| `InhA_exact_IC50_working.csv` | 22 | Working set of exact IC50 activity records with target, assay, activity and compound metadata. |
| `InhA_exact_IC50_with_pIC50.csv` | 23 | Exact IC50 activity records with an added `pIC50` field. |
| `InhA_primary_single_measurement.csv` | 23 | Primary modelling activity table containing the selected single measurement per compound and its activity/assay metadata. |
| `InhA_repeated_measurements_sensitivity.csv` | 23 | Retained repeated activity measurements for sensitivity/audit purposes; not the primary one-measurement-per-compound modelling table. |
| `InhA_compound_activity_multiplicity.csv` | 8 | Compound/activity-level multiplicity and duplicate/validity flags, including the associated nM value and `pIC50`. |
| `InhA_standardized_structures.csv` | 6 | Original and standardized SMILES plus fragment-count and heavy-atom fields for each compound. |
| `InhA_scaffold_analysis.csv` | 4 | Compound-level `pIC50`, Bemis–Murcko scaffold SMILES and scaffold atom count. |
| `InhA_scaffold_split_assignments.csv` | 25 | Activity/compound metadata augmented with scaffold identity and a `dataset` assignment. |
| `InhA_repeated_scaffold_splits.csv` | 4 | Repeated outer split assignments, including split number, train/test partition and scaffold SMILES. |
| `InhA_molecular_descriptors_variable.csv` | 175 | Compound identifier plus 174 variable RDKit molecular descriptor columns. |
| `InhA_morgan_fingerprints.csv` | 2,049 | Compound identifier plus 2,048 Morgan fingerprint columns (`Morgan_0`–`Morgan_2047`). |
| `InhA_QSAR_primary_descriptors.csv` | 179 | Primary modelling table combining five identifier/activity fields with 174 molecular descriptors. |
| `InhA_QSAR_primary_fingerprints.csv` | 2,053 | Primary modelling table combining five identifier/activity fields with 2,048 Morgan fingerprint columns. |
| `InhA_QSAR_primary_combined.csv` | 2,227 | Combined primary table containing five identifier/activity fields, 174 descriptors and 2,048 Morgan fingerprint columns. |

## Activity and assay fields

The following field definitions apply where those columns occur:

| Field | Description |
|---|---|
| `target_chembl_id` | ChEMBL identifier for the biological target. The project target is CHEMBL1849. |
| `target_name` | Target name as returned in the ChEMBL record. |
| `assay_id` | ChEMBL assay record identifier. |
| `assay_chembl_id` | ChEMBL assay identifier. |
| `assay_document_id` | Identifier for the associated ChEMBL document/publication record. |
| `assay_description` | Textual description of the assay. |
| `assay_organism` | Organism associated with the assay record. |
| `assay_strain` | Strain field associated with the assay record, where supplied. |
| `confidence_score` | ChEMBL target-assignment confidence score. |
| `activity_id` | ChEMBL activity-record identifier. |
| `standard_type` | Standardised activity endpoint name, e.g. IC50. |
| `standard_relation` | Relation operator associated with the reported activity value. |
| `standard_value` | Standardised numeric activity value. Interpret together with `standard_units` and `standard_relation`. |
| `standard_units` | Unit associated with `standard_value`. |
| `pchembl_value` | ChEMBL-provided pChEMBL value, where available; this is distinct from the project's derived `pIC50` field. |
| `standard_flag` | ChEMBL standardisation flag. |
| `data_validity_comment` | ChEMBL data-validity annotation, where available. |
| `potential_duplicate` | Duplicate flag retained from the activity record/curation workflow. |
| `activity_comment` | Free-text activity comment, where supplied. |
| `molregno` | ChEMBL internal molecule registration number. |
| `molecule_chembl_id` | ChEMBL molecule identifier. |
| `canonical_smiles` | Canonical SMILES supplied with the activity record. |
| `pIC50` | Project-derived logarithmic potency value for the selected IC50 measurement. |
| `assay_type`, `assay_test_type`, `assay_category` | Assay classification fields included in the assay-level review table. |
| `activity_records` | Number of activity records represented in the assay-level review. |
| `distinct_compounds` | Number of distinct compounds represented in the assay-level review. |
| `reported_endpoints` | Endpoint(s) recorded for the assay-level review. |

## Structure and scaffold fields

| Field | Description |
|---|---|
| `original_smiles` | SMILES representation before the recorded standardisation step. |
| `standardized_smiles` | SMILES representation after the recorded standardisation step. |
| `original_fragment_count` | Number of fragments in the original structure representation. |
| `standardized_fragment_count` | Number of fragments after standardisation. |
| `heavy_atom_count` | Number of heavy atoms in the standardized structure. |
| `scaffold_smiles` | Bemis–Murcko scaffold represented as SMILES. |
| `scaffold_atom_count` | Number of atoms in the recorded scaffold. |
| `split` | Repeated outer split index. The inspected dataset contains ten repeated splits. |
| `partition` | Split partition label, such as `train` or `test`. |
| `dataset` | Dataset assignment label recorded in the scaffold-split assignment table. Confirm its exact values in the CSV before relying on any assumed label vocabulary. |

## Molecular descriptor fields

`InhA_molecular_descriptors_variable.csv` contains `molecule_chembl_id` and 174 variable RDKit 2D descriptor fields. These include physicochemical, topological, surface-area, charge, ring/count and functional-group descriptors. Descriptor names are retained as RDKit-generated column names (for example, `MolWt`, `TPSA`, `MolLogP`, `NumHDonors`, `NumRotatableBonds`, `Ipc`, and `fr_amide`). The full descriptor names are present in the CSV header; the primary descriptor modelling table contains the same 174 descriptor features alongside the five primary identifier/activity fields.

## Morgan fingerprint fields

`InhA_morgan_fingerprints.csv` contains `molecule_chembl_id` and 2,048 binary fingerprint feature columns, named sequentially from `Morgan_0` to `Morgan_2047`. The fingerprint modelling table includes the five primary identifier/activity fields in addition to these 2,048 features. The combined modelling table contains both the 174 variable descriptors and the 2,048 Morgan fingerprint columns.

## Interpretation and handling notes

1. Do not treat the raw activity table, working exact-IC50 table, curated primary table and repeated-measurement sensitivity table as interchangeable. They represent different stages or purposes in the curation workflow.
2. Do not treat ChEMBL `pchembl_value` and the project's `pIC50` as interchangeable. The latter is explicitly calculated from the selected IC50 value in nM.
3. Do not use the identifier, assay metadata, `standard_value` or `pIC50` columns as molecular features. The modelling feature matrices are the descriptor and fingerprint columns, respectively.
4. The combined table contains both feature representations. It is a convenience dataset, not a third independent molecular representation.
5. Repeated scaffold-split records are not independent compounds. Compound-level summaries should account for repeated predictions across outer splits.
6. The schema report confirms column names and counts, but it does not establish missing-value patterns, data types, units for every row, or the exact values/categories of every categorical field. Those require direct inspection of the CSV contents.
