# Computational environment record

This document records the package versions inspected in the project's two Python environments. It distinguishes the legacy environment used for the original modelling work from the separate virtual environment used for figure generation.

## 1. Legacy modelling environment

The system Python environment was inspected outside the project's `.venv` using `/usr/bin/python3`.

| Component | Verified version / status |
|---|---|
| Python | 3.8.10 |
| NumPy | 1.17.4 |
| SciPy | 1.3.3 |
| Joblib | 0.14.0 |
| scikit-learn | 0.22.2.post1 |
| RDKit | 2019.09.1 |
| Matplotlib | 3.1.2 |
| pandas | Not installed in this environment at the time of inspection |

The Python executable was `/usr/bin/python3`.

## 2. Figure-generation environment

The project's `.venv` was separately inspected and reported the following versions:

| Component | Verified version / status |
|---|---|
| Python | 3.8.10 |
| pandas | 2.0.3 |
| NumPy | 1.24.4 |
| Matplotlib | 3.7.5 |
| scikit-learn | Not installed |
| RDKit | Not installed |

## 3. Reproducibility qualification

These records describe the environments as inspected; they are not a single, fully resolved environment specification. In particular, pandas was absent from the legacy modelling environment, while scikit-learn and RDKit were absent from the figure-generation virtual environment. The repository should therefore not claim that either environment, as currently recorded, independently reproduces every stage of data processing, molecular feature generation, modelling and figure generation.

The original modelling environment's installed package versions are preserved here as historical environment evidence. A complete lockfile or `requirements.txt` should only be created after the exact dependencies required by each retained script have been checked and tested together. Do not install or upgrade packages into the legacy environment merely to make this record appear complete.

## 4. Scope of verification

The version checks establish installed package versions, not the exact package versions used by every historical script execution. They also do not verify operating-system libraries, BLAS implementation, CPU architecture, random-number generator state beyond parameters recorded in scripts, or package build provenance. Where these details are not recorded, they should not be claimed.
