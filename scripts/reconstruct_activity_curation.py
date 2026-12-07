#!/usr/bin/env python3
"""
Reconstructed activity-curation workflow for the MTB InhA QSAR project.

This is a transparent reconstruction from the committed CSV snapshots. It is
not the original historical extraction/curation script. It starts from the
provided ChEMBL activity export and does not reproduce the original ChEMBL
API request or retrieve a fresh ChEMBL v37 snapshot.

Run from the repository root:
    python3 scripts/reconstruct_activity_curation.py

Outputs are written to data/reconstructed_activity_curation/ so that the
committed reference CSVs are never overwritten.
Only the Python standard library is required.
"""

import csv
import math
import os
from collections import Counter, defaultdict

RAW_PATH = "data/processed/target_ic50_nM_raw.csv"
REFERENCE_DIR = "data/processed"
OUTPUT_DIR = "data/reconstructed_activity_curation"

EXPECTED = {
    "raw_records": 659,
    "working_records": 402,
    "primary_records": 325,
    "repeated_records": 29,
    "multiplicity_records": 99,
}

MUTANT_PATTERN_TERMS = ("mutant", "mutated", "variant", "s94a")
EXCLUDED_ASSAY_IDS = {"902593"}


def read_csv(path):
    with open(path, "r", newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows, fieldnames):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def is_mutant_specific(description):
    text = (description or "").lower()
    return any(term in text for term in MUTANT_PATTERN_TERMS)


def pIC50_from_nM(value):
    concentration = float(value)
    if concentration <= 0:
        raise ValueError("IC50 must be positive; received {!r}".format(value))
    return round(9.0 - math.log10(concentration), 4)


def compare_activity_ids(generated, reference_path):
    if not os.path.exists(reference_path):
        return "REFERENCE MISSING: {}".format(reference_path)
    reference = read_csv(reference_path)
    generated_ids = sorted(row["activity_id"] for row in generated)
    reference_ids = sorted(row["activity_id"] for row in reference)
    if generated_ids == reference_ids:
        return "PASS: activity_id set and record count match ({})".format(len(generated_ids))
    generated_set, reference_set = set(generated_ids), set(reference_ids)
    return (
        "FAIL: generated={} reference={} missing_from_generated={} "
        "extra_in_generated={}".format(
            len(generated_ids),
            len(reference_ids),
            len(reference_set - generated_set),
            len(generated_set - reference_set),
        )
    )


def main():
    raw = read_csv(RAW_PATH)
    if not raw:
        raise RuntimeError("Raw activity export is empty: {}".format(RAW_PATH))

    # Stage A: identify the InhA records within the supplied target activity
    # export. The stored raw file is already restricted to CHEMBL1849,
    # IC50 and nM; these conditions are still stated explicitly here.
    inhA_exact = []
    exclusion_audit = []
    for row in raw:
        reasons = []
        if row.get("target_chembl_id") != "CHEMBL1849":
            reasons.append("target_not_CHEMBL1849")
        if row.get("standard_type") != "IC50":
            reasons.append("endpoint_not_IC50")
        if row.get("standard_units") != "nM":
            reasons.append("unit_not_nM")
        if row.get("standard_relation") != "=":
            reasons.append("relation_not_exact")
        if "inha" not in (row.get("assay_description") or "").lower():
            reasons.append("assay_description_not_InhA")

        included = not reasons
        audit_row = dict(row)
        audit_row["curation_stage"] = "working_exact_InhA_IC50"
        audit_row["included"] = "yes" if included else "no"
        audit_row["exclusion_reason"] = ";".join(reasons)
        exclusion_audit.append(audit_row)
        if included:
            inhA_exact.append(dict(row))

    # Stage B: derive pIC50 using the project convention:
    # pIC50 = 9 - log10(IC50 in nM), rounded to four decimal places.
    with_pic50 = []
    for row in inhA_exact:
        item = dict(row)
        item["pIC50"] = "{:.4f}".format(pIC50_from_nM(row["standard_value"]))
        with_pic50.append(item)

    # Stage C: construct the primary candidate pool. The committed data
    # support exclusion of assay 902593, ChEMBL-flagged potential duplicates,
    # and mutant-specific assays (including S94A records whose descriptions
    # do not contain the word "mutant").
    eligible = [
        row for row in with_pic50
        if row.get("assay_id") not in EXCLUDED_ASSAY_IDS
        and row.get("potential_duplicate") != "1"
        and not is_mutant_specific(row.get("assay_description"))
    ]

    by_compound = defaultdict(list)
    for row in eligible:
        by_compound[row["molecule_chembl_id"]].append(row)

    primary = []
    repeated = []
    for compound_id in sorted(by_compound):
        records = by_compound[compound_id]
        if len(records) == 1:
            primary.append(records[0])
        else:
            repeated.extend(records)

    # Stage D: multiplicity table is an audit of every compound with more
    # than one record in the 402-row working set, before the Stage C exclusions.
    all_working_by_compound = defaultdict(list)
    for row in with_pic50:
        all_working_by_compound[row["molecule_chembl_id"]].append(row)

    multiplicity_fields = [
        "molecule_chembl_id", "activity_id", "assay_id",
        "assay_document_id", "standard_value_nM", "pIC50",
        "potential_duplicate", "data_validity_comment",
    ]
    multiplicity = []
    for compound_id, records in all_working_by_compound.items():
        if len(records) > 1:
            for row in records:
                multiplicity.append({
                    "molecule_chembl_id": compound_id,
                    "activity_id": row["activity_id"],
                    "assay_id": row["assay_id"],
                    "assay_document_id": row["assay_document_id"],
                    "standard_value_nM": row["standard_value"],
                    "pIC50": row["pIC50"],
                    "potential_duplicate": row["potential_duplicate"],
                    "data_validity_comment": row["data_validity_comment"],
                })

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    activity_fields = list(with_pic50[0].keys())
    write_csv(os.path.join(OUTPUT_DIR, "InhA_exact_IC50_working_reconstructed.csv"),
              inhA_exact, list(inhA_exact[0].keys()))
    write_csv(os.path.join(OUTPUT_DIR, "InhA_exact_IC50_with_pIC50_reconstructed.csv"),
              with_pic50, activity_fields)
    write_csv(os.path.join(OUTPUT_DIR, "InhA_primary_single_measurement_reconstructed.csv"),
              primary, activity_fields)
    write_csv(os.path.join(OUTPUT_DIR, "InhA_repeated_measurements_sensitivity_reconstructed.csv"),
              repeated, activity_fields)
    write_csv(os.path.join(OUTPUT_DIR, "InhA_compound_activity_multiplicity_reconstructed.csv"),
              multiplicity, multiplicity_fields)
    write_csv(os.path.join(OUTPUT_DIR, "activity_curation_inclusion_audit.csv"),
              exclusion_audit, list(exclusion_audit[0].keys()))

    # Compare reconstructed activity IDs with the committed reference files.
    checks = [
        ("working", inhA_exact, os.path.join(REFERENCE_DIR, "InhA_exact_IC50_working.csv")),
        ("working_with_pIC50", with_pic50, os.path.join(REFERENCE_DIR, "InhA_exact_IC50_with_pIC50.csv")),
        ("primary", primary, os.path.join(REFERENCE_DIR, "InhA_primary_single_measurement.csv")),
        ("repeated", repeated, os.path.join(REFERENCE_DIR, "InhA_repeated_measurements_sensitivity.csv")),
        ("multiplicity", multiplicity, os.path.join(REFERENCE_DIR, "InhA_compound_activity_multiplicity.csv")),
    ]

    report = []
    report.append("RECONSTRUCTED ACTIVITY-CURATION VALIDATION")
    report.append("Raw source: {}".format(RAW_PATH))
    report.append("Output directory: {}".format(OUTPUT_DIR))
    report.append("")
    report.append("Record counts:")
    counts = {
        "raw_records": len(raw),
        "working_records": len(inhA_exact),
        "working_unique_compounds": len(set(x["molecule_chembl_id"] for x in with_pic50)),
        "eligible_after_documented_exclusions": len(eligible),
        "primary_records": len(primary),
        "repeated_records": len(repeated),
        "repeated_compounds": len(set(x["molecule_chembl_id"] for x in repeated)),
        "multiplicity_records": len(multiplicity),
        "multiplicity_compounds": len(set(x["molecule_chembl_id"] for x in multiplicity)),
    }
    for key, value in counts.items():
        report.append("  {}: {}".format(key, value))

    report.append("")
    report.append("Reference comparisons (activity_id set):")
    for label, generated, reference_path in checks:
        report.append("  {}: {}".format(label, compare_activity_ids(generated, reference_path)))

    report.append("")
    report.append("Filter counts:")
    report.append("  relation not exact: {}".format(
        sum(1 for x in raw if x.get("standard_relation") != "=")))
    report.append("  assay description lacks InhA: {}".format(
        sum(1 for x in raw if "inha" not in (x.get("assay_description") or "").lower())))
    report.append("  assay 902593 in working set: {}".format(
        sum(1 for x in with_pic50 if x.get("assay_id") in EXCLUDED_ASSAY_IDS)))
    report.append("  potential_duplicate=1 in working set: {}".format(
        sum(1 for x in with_pic50 if x.get("potential_duplicate") == "1")))
    report.append("  mutant/S94A-specific in working set: {}".format(
        sum(1 for x in with_pic50 if is_mutant_specific(x.get("assay_description")))))

    report_text = "\n".join(report) + "\n"
    report_path = os.path.join(OUTPUT_DIR, "validation_report.txt")
    with open(report_path, "w", encoding="utf-8") as handle:
        handle.write(report_text)

    print(report_text)
    if len(raw) != EXPECTED["raw_records"]:
        raise SystemExit("Raw record count differs from the committed audit baseline.")
    if len(inhA_exact) != EXPECTED["working_records"]:
        raise SystemExit("Working-set reconstruction did not reach the expected count.")
    if len(primary) != EXPECTED["primary_records"]:
        raise SystemExit("Primary-set reconstruction did not reach the expected count.")
    if len(repeated) != EXPECTED["repeated_records"]:
        raise SystemExit("Repeated-measurement reconstruction did not reach the expected count.")
    if len(multiplicity) != EXPECTED["multiplicity_records"]:
        raise SystemExit("Multiplicity reconstruction did not reach the expected count.")
    if any("FAIL:" in line or "REFERENCE MISSING:" in line for line in report):
        raise SystemExit("One or more reference comparisons failed; inspect validation_report.txt.")


if __name__ == "__main__":
    main()
