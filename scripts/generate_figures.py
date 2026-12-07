import os
import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)

# Consistent publication-style formatting
plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.labelsize": 10,
    "figure.figsize": (8, 5),
    "axes.spines.top": False,
    "axes.spines.right": False
})

# --------------------------------------------------
# 1. Baseline model comparison
# --------------------------------------------------
baseline = pd.read_csv(
    "results/InhA_QSAR_baseline_split_results.csv"
)

summary = (
    baseline.groupby(["representation", "model"])
    [["MAE", "RMSE", "R2"]]
    .agg(["mean", "std"])
)

models = ["RandomForest", "SVR", "Ridge"]
representations = ["Descriptors", "Fingerprints"]

fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))

for ax, metric in zip(axes, ["MAE", "RMSE", "R2"]):
    x = np.arange(len(models))
    width = 0.35

    for i, representation in enumerate(representations):
        means = [
            summary.loc[(representation, model), (metric, "mean")]
            for model in models
        ]
        stds = [
            summary.loc[(representation, model), (metric, "std")]
            for model in models
        ]

        ax.bar(
            x + (i - 0.5) * width,
            means,
            width,
            yerr=stds,
            capsize=3,
            label=representation
        )

    ax.set_title(metric)
    ax.set_xticks(x)
    ax.set_xticklabels(models, rotation=20)
    ax.set_ylabel("Score")
    ax.grid(axis="y", alpha=0.25)

axes[0].legend(frameon=False)
fig.suptitle(
    "Baseline QSAR performance under repeated scaffold-based validation",
    y=1.04
)
fig.tight_layout()
fig.savefig("figures/baseline_model_comparison.png", bbox_inches="tight")
plt.close(fig)

# --------------------------------------------------
# 2. Nested SVR performance across outer splits
# --------------------------------------------------
nested = pd.read_csv("results/InhA_nested_SVR_results.csv")
nested = nested.sort_values("split")

fig, ax = plt.subplots(figsize=(8, 5))
x = nested["split"].astype(str)

ax.plot(x, nested["outer_mae"], marker="o", label="MAE")
ax.plot(x, nested["outer_rmse"], marker="s", label="RMSE")

ax.set_xlabel("Outer scaffold split")
ax.set_ylabel("Prediction error (pIC50 units)")
ax.set_title("Nested SVR performance across 10 outer splits")
ax.legend(frameon=False)
ax.grid(alpha=0.25)

fig.tight_layout()
fig.savefig("figures/nested_svr_performance.png", bbox_inches="tight")
plt.close(fig)

# --------------------------------------------------
# 3. Applicability domain: similarity versus error
# --------------------------------------------------
ad = pd.read_csv(
    "results/InhA_applicability_domain_results.csv"
)

fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(
    ad["max_train_similarity"],
    ad["absolute_error"],
    alpha=0.45,
    s=20
)

ax.set_xlabel("Maximum Tanimoto similarity to training compounds")
ax.set_ylabel("Absolute prediction error (pIC50 units)")
ax.set_title(
    "Applicability-domain assessment across test predictions"
)
ax.grid(alpha=0.25)

fig.tight_layout()
fig.savefig("figures/similarity_vs_prediction_error.png",
            bbox_inches="tight")
plt.close(fig)

# --------------------------------------------------
# 4. Computational workflow schematic
# --------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 3.8))
ax.set_xlim(0, 12)
ax.set_ylim(0, 4)
ax.axis("off")

steps = [
    ("ChEMBL v37", "InhA target\nCHEMBL1849"),
    ("Activity curation", "Exact IC50\nselection"),
    ("Endpoint", "IC50 to\npIC50"),
    ("Molecular features", "2D descriptors\nMorgan fingerprints"),
    ("Validation", "10 scaffold-based\ntrain/test splits"),
    ("Modelling", "RF, SVR, Ridge\nNested SVR tuning"),
    ("Evaluation", "MAE, RMSE, R²\nApplicability domain")
]

positions = np.linspace(0.9, 11.1, len(steps))

for i, (heading, detail) in enumerate(steps):
    x = positions[i]
    ax.text(
        x, 2.2, heading + "\n\n" + detail,
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.5", fc="white", ec="black"),
        fontsize=8.5
    )
    if i < len(steps) - 1:
        ax.annotate(
            "",
            xy=(positions[i + 1] - 0.65, 2.2),
            xytext=(x + 0.65, 2.2),
            arrowprops=dict(arrowstyle="->", lw=1.2)
        )

ax.set_title(
    "Computational workflow for InhA inhibitor QSAR modelling",
    pad=12
)

fig.tight_layout()
fig.savefig("figures/computational_workflow.png", bbox_inches="tight")
plt.close(fig)

# --------------------------------------------------
# Summary report
# --------------------------------------------------
print("\nFIGURES GENERATED")
for name in sorted(os.listdir("figures")):
    if name.endswith(".png"):
        print(" - figures/" + name)

print("\nBASELINE MEAN ± SD")
print(summary.round(3).to_string())

print("\nNESTED SVR MEAN ± SD")
for metric in ["outer_mae", "outer_rmse", "outer_r2"]:
    print(
        metric,
        f"{nested[metric].mean():.3f} ± {nested[metric].std():.3f}"
    )

print("\nAPPLICABILITY DOMAIN")
print("Prediction records:", len(ad))
print("Unique compounds:", ad["molecule_chembl_id"].nunique())
print("Mean maximum similarity:",
      round(ad["max_train_similarity"].mean(), 3))
print("Mean absolute error:",
      round(ad["absolute_error"].mean(), 3))

print("\nCompleted.")
