# Network Traffic Anomaly Detection

A reproducible first project at the intersection of **network security and machine learning**: comparing simple detection baselines on public intrusion-detection datasets, with attention to class imbalance, feature redundancy, and data leakage.

> **Status: planning (Week 1) — as of 2026-12-22.**
> There are no experiments or results yet. This repository is updated weekly; anything not done is marked as not done.

## Question

Under class imbalance and feature redundancy, which features and models work best for network intrusion detection — and at what cost in false positives and compute?

Planned comparisons: logistic regression, random forest, optionally gradient-boosted trees, and an MLP; class weighting or resampling; feature selection. Accuracy alone will not be used to judge a model.

The scope may be narrowed after the Week 1 reading and EDA. Any change will be recorded in the weekly log.

## Data

Candidate public datasets (not yet downloaded or chosen — see [data/README.md](data/README.md)):

- **CICIDS2017** — labelled flow features from benign traffic and several attack families.
- **UNSW-NB15** — nine attack categories, with a separate train/test split.

Raw and processed data will not be committed to this repository.

## Six-week plan (6–8 h per week)

| Week | Focus | Deliverable | Status |
| --- | --- | --- | --- |
| 1 | Choose a dataset, check its terms, small-sample EDA, read 3 papers | EDA notes; 3 paper notes | Not started |
| 2 | Cleaning, leakage-aware evaluation split, LR and RF baselines | Evaluation script; baseline table | Not started |
| 3 | Class imbalance handling, feature selection, model comparison | Comparison table | Not started |
| 4 | Error analysis; optional cross-dataset test or MLP | Error analysis notes | Not started |
| 5 | Write the English report (5–8 pages) with figures | Report draft | Not started |
| 6 | Repository cleanup and a one-page brief | Public v1.0 | Not started |

## Evaluation

- Primary metrics: Precision, Recall, F1, PR-AUC, and FPR — macro and per attack class — plus the confusion matrix.
- Report training time and inference cost for each model.
- Use the held-out test set once, for final evaluation only. No feature selection, tuning, or resampling on the test set.
- Deduplicate before splitting. Drop or justify IP / timestamp features (leakage risk). Handle `NaN` / `inf` values explicitly.
- Fix random seeds and report the environment and package versions.
- Errors and limitations go in the report: what failed is as useful as what worked.

## Repository layout

```text
README.md          this file
weekly-log.md      short weekly entries: goal, done, stuck, next
requirements.txt   Python dependencies (to be pinned once the environment is fixed)
data/              data notes only; raw and processed data are ignored by git
notebooks/         exploratory notebooks
scripts/           reusable evaluation / training scripts
```

## Weekly log

See [weekly-log.md](weekly-log.md). Current state: planning only; no results to report yet.

## Possible extensions (not commitments)

- Cross-dataset generalisation (train on one dataset, test on another).
- Adversarial robustness, poisoning, or privacy-preserving experiments.
- Interpretability of the strongest model.

## License and data terms

A license for this repository's code has not been chosen yet. Dataset terms belong to their providers; the dataset papers should be cited when results are reported.
