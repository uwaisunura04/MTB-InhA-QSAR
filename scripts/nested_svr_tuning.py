import csv
import math
import itertools
from collections import defaultdict

from sklearn.svm import SVR
from sklearn.model_selection import GroupKFold
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def read_csv(filename):
    with open(filename, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

data = read_csv("data/processed/InhA_QSAR_primary_fingerprints.csv")
split_rows = read_csv("data/processed/InhA_repeated_scaffold_splits.csv")

metadata = {
    "molecule_chembl_id", "standard_value",
    "pIC50", "assay_id", "assay_document_id"
}

features = [c for c in data[0] if c not in metadata]
data_map = {r["molecule_chembl_id"]: r for r in data}

splits = defaultdict(lambda: {"train": [], "test": []})

for row in split_rows:
    splits[row["split"]][row["partition"]].append(
        row["molecule_chembl_id"]
    )

parameter_grid = list(itertools.product(
    [0.1, 1, 10, 100],
    [0.0001, 0.001, 0.01, 0.1],
    [0.05, 0.1, 0.2, 0.3]
))

results = []

for split_number in sorted(splits, key=int):
    train_ids = splits[split_number]["train"]
    test_ids = splits[split_number]["test"]

    X_train = [
        [float(data_map[mid][f]) for f in features]
        for mid in train_ids
    ]
    y_train = [float(data_map[mid]["pIC50"]) for mid in train_ids]
    groups = [
        next(r["scaffold_smiles"] for r in split_rows
             if r["split"] == split_number
             and r["partition"] == "train"
             and r["molecule_chembl_id"] == mid)
        for mid in train_ids
    ]

    X_test = [
        [float(data_map[mid][f]) for f in features]
        for mid in test_ids
    ]
    y_test = [float(data_map[mid]["pIC50"]) for mid in test_ids]

    cv = GroupKFold(n_splits=5)
    best_mae = float("inf")
    best_params = None

    for C, gamma, epsilon in parameter_grid:
        fold_maes = []

        for inner_train, inner_valid in cv.split(
            X_train, y_train, groups
        ):
            model = SVR(
                kernel="rbf",
                C=C,
                gamma=gamma,
                epsilon=epsilon
            )

            X_inner_train = [X_train[i] for i in inner_train]
            y_inner_train = [y_train[i] for i in inner_train]
            X_inner_valid = [X_train[i] for i in inner_valid]
            y_inner_valid = [y_train[i] for i in inner_valid]

            model.fit(X_inner_train, y_inner_train)
            predictions = model.predict(X_inner_valid)

            fold_maes.append(
                mean_absolute_error(y_inner_valid, predictions)
            )

        mean_inner_mae = sum(fold_maes) / len(fold_maes)

        if mean_inner_mae < best_mae:
            best_mae = mean_inner_mae
            best_params = (C, gamma, epsilon)

    C, gamma, epsilon = best_params

    final_model = SVR(
        kernel="rbf",
        C=C,
        gamma=gamma,
        epsilon=epsilon
    )

    final_model.fit(X_train, y_train)
    predictions = final_model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = math.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    results.append({
        "split": split_number,
        "train_size": len(train_ids),
        "test_size": len(test_ids),
        "C": C,
        "gamma": gamma,
        "epsilon": epsilon,
        "inner_cv_mae": best_mae,
        "outer_mae": mae,
        "outer_rmse": rmse,
        "outer_r2": r2
    })

    print(
        "Split", split_number,
        "| Best parameters:", best_params,
        "| Inner MAE:", round(best_mae, 3),
        "| Outer MAE:", round(mae, 3),
        "| Outer RMSE:", round(rmse, 3),
        "| Outer R2:", round(r2, 3)
    )

with open("results/InhA_nested_SVR_results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
    writer.writeheader()
    writer.writerows(results)

print("\nNESTED SVR SUMMARY")

for metric in ["outer_mae", "outer_rmse", "outer_r2"]:
    values = [r[metric] for r in results]
    mean = sum(values) / len(values)
    sd = math.sqrt(
        sum((x - mean) ** 2 for x in values) / (len(values) - 1)
    )
    print(metric, "| Mean:", round(mean, 3), "| SD:", round(sd, 3))

print("\nResults saved: InhA_nested_SVR_results.csv")
