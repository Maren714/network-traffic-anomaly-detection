# Weekly Log

Short and honest: what I did, what broke, and what comes next. New entries are appended; old entries are not rewritten.

## Plan and status

| Week | Focus | Status |
| --- | --- | --- |
| 1 | Choose a dataset, check its terms, small-sample EDA, read 3 papers | In progress — sample and EDA done; paper reading pending |
| 2 | Cleaning, leakage-aware split, LR and RF baselines | Not started |
| 3 | Class imbalance, feature selection, model comparison | Not started |
| 4 | Error analysis; optional cross-dataset test or MLP | Not started |
| 5 | English report draft | Not started |
| 6 | Repository cleanup and public v1.0 | Not started |

## Week 1 — 2026-12-22

- **Goal:** pick CICIDS2017 or UNSW-NB15, download a small sample, do a first EDA, read three introductory papers on intrusion detection and imbalanced learning.
- **Done:**
  - created the public repository and the project skeleton;
  - chose CICIDS2017 for the first version and downloaded one day-file as the initial small sample: `Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv` (170,366 rows, 79 columns, 52,023,263 bytes, SHA-256 `d67066211fb1689c78406f1506f4c44704ecb92088353d5c96d96d6474eb819d`);
  - wrote and ran [scripts/eda_first_look.py](scripts/eda_first_look.py) (standard library only) to get row/label counts, exact duplicates, empty/inf/NaN cells and column-name problems;
  - results are in [results/eda_summary.md](results/eda_summary.md), [results/eda_summary.json](results/eda_summary.json) and [results/label_counts.csv](results/label_counts.csv).
- **Key numbers:** BENIGN 168,186 (98.72%); Web Attack - Brute Force 1,507; XSS 652; Sql Injection 21. 6,066 exact duplicate rows (3.56%). 135 rows contain inf/NaN. `Fwd Header Length` occurs twice; raw Web Attack labels contain U+FFFD.
- **Not done yet:** all three paper notes. No cleaning, split, feature selection or model has been run.
- **Stuck on / decisions:** the official CICIDS2017 page goes through a download form; for this first sample I used the unofficial Hugging Face mirror `bencorn/CICIDS2017` (`csvs/MachineLearningCSV.zip`) and extracted only the one CSV. Provenance and checksum are recorded in [data/README.md](data/README.md). Raw data is ignored by git.
- **Next:** finish Week 1 by reading the CICIDS2017 dataset paper and two more papers on intrusion detection / imbalanced learning; then start Week 2 (dedupe, handle inf/NaN, leakage-aware train/test split, LR and RF baselines).

## Entry template (copy for each new week)

### Week N — YYYY-MM-DD

- **Goal:**
- **Done:**
- **Evidence** (commit, notebook, figure, link):
- **Stuck on / decisions:**
- **Next week:**
