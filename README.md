# Network Traffic Anomaly Detection

A reproducible first project at the intersection of **network security and machine learning**: comparing simple detection baselines on public intrusion-detection datasets, with attention to class imbalance, feature redundancy, and data leakage.

> **Status: Week 1 in progress — 2026-12-22.**
> One CICIDS2017 file is downloaded and the first EDA is complete. No models have been trained yet and the paper reading is not finished. This repository is updated weekly; anything not done is marked as not done.

## Question

Under class imbalance and feature redundancy, which features and models work best for network intrusion detection — and at what cost in false positives and compute?

Planned comparisons: logistic regression, random forest, optionally gradient-boosted trees, and an MLP; class weighting or resampling; feature selection. Accuracy alone will not be used to judge a model.

The scope may be narrowed after the Week 1 reading and EDA. Any change will be recorded in the weekly log.

## Data

**Current sample:** one day-file from **CICIDS2017** — `Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv` (170,366 rows, 79 columns). Dataset provenance, mirror and checksum are recorded in [data/README.md](data/README.md). Raw and processed data are not committed to this repository.

**Later candidate:** UNSW-NB15, for an optional cross-dataset check.

## First EDA — 2026-12-22

Run with [scripts/eda_first_look.py](scripts/eda_first_look.py) (Python standard library only). Full outputs: [results/eda_summary.md](results/eda_summary.md), [results/eda_summary.json](results/eda_summary.json), [results/label_counts.csv](results/label_counts.csv).

| Label (readable) | Rows | Share | After exact dedupe |
| --- | ---: | ---: | ---: |
| BENIGN | 168,186 | 98.7204% | 162,157 |
| Web Attack - Brute Force | 1,507 | 0.8846% | 1,470 |
| Web Attack - XSS | 652 | 0.3827% | 652 |
| Web Attack - Sql Injection | 21 | 0.0123% | 21 |
| **Total** | **170,366** | **100%** | **164,300** |

What stands out:

- **Severe class imbalance:** an all-BENIGN classifier would already score 98.72% accuracy and catch no attack. Only 1.28% of rows are attacks; Sql Injection has just 21 rows, so its per-class results will be unreliable on this sample.
- **Duplicates:** 6,066 exact duplicate rows (3.56%). They must be removed before splitting into train/test, otherwise the same flow can leak across both sides.
- **Non-finite values:** 135 rows contain inf/NaN. `Flow Bytes/s` has 115 inf + 20 NaN; `Flow Packets/s` has 135 inf. No empty cells.
- **Duplicate column name:** `Fwd Header Length` appears twice (79 columns, 78 unique names).
- **Damaged label text:** the raw Web Attack labels contain U+FFFD where a dash was lost. The readable `label` replaces it with `-`; `label_raw` in `label_counts.csv` keeps the original.

These are observations only. No cleaning, feature choice, split or model has been done yet — those are Week 2 work.

## Six-week plan (6–8 h per week)

| Week | Focus | Deliverable | Status |
| --- | --- | --- | --- |
| 1 | Choose a dataset, check its terms, small-sample EDA, read 3 papers | EDA notes; 3 paper notes | In progress — sample and EDA done; paper reading pending |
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
requirements.txt   Python dependencies (pandas, scikit-learn, matplotlib, jupyterlab; to be pinned)
data/              data notes; raw and processed data are ignored by git
scripts/           code; start with eda_first_look.py
results/           small committed outputs: EDA summary, label counts
notebooks/         exploratory notebooks (not used yet)
```

## Weekly log

See [weekly-log.md](weekly-log.md). Current state: Week 1 sample and first EDA done; no models yet.

## Possible extensions (not commitments)

- Cross-dataset generalisation (train on one dataset, test on another).
- Adversarial robustness, poisoning, or privacy-preserving experiments.
- Interpretability of the strongest model.

## License and data terms

A license for this repository's code has not been chosen yet. Dataset terms belong to their providers; the dataset papers should be cited when results are reported.
