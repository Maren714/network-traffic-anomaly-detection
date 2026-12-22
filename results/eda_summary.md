# First EDA — CICIDS2017 Thursday morning (Web Attacks)

Date: 2026-12-22

- Input (not committed): `data/raw/Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv`
- Script: [`scripts/eda_first_look.py`](../scripts/eda_first_look.py) (Python standard library only)
- Raw outputs: [`eda_summary.json`](eda_summary.json), [`label_counts.csv`](label_counts.csv)
- SHA-256 of input: `d67066211fb1689c78406f1506f4c44704ecb92088353d5c96d96d6474eb819d`
- Source/provenance: see [`data/README.md`](../data/README.md)
- This is one of the eight CICIDS2017 day-files, not the whole dataset. Everything below is descriptive; no cleaning, split or model has been done yet.

## Shape and labels

170,366 rows × 79 columns. There are 78 unique column names because `Fwd Header Length` appears twice. No rows have a wrong field count.

| Label (readable) | Rows | Share | Rows after exact dedupe |
| --- | ---: | ---: | ---: |
| BENIGN | 168,186 | 98.7204% | 162,157 |
| Web Attack - Brute Force | 1,507 | 0.8846% | 1,470 |
| Web Attack - XSS | 652 | 0.3827% | 652 |
| Web Attack - Sql Injection | 21 | 0.0123% | 21 |
| **Total** | **170,366** | **100%** | **164,300** |

The raw Web Attack label strings contain U+FFFD (the replacement character) where a dash was lost. The table uses a readable form with `-`; the raw strings are kept in `label_counts.csv` as `label_raw`.

## Data-quality observations

- **Duplicates:** 6,066 exact duplicate rows (3.5606%) → 164,300 unique rows. Duplicates must go before the train/test split; otherwise the same flow can appear on both sides.
- **Empty cells:** 0.
- **Infinite values:** 250 cells — `Flow Bytes/s` 115, `Flow Packets/s` 135.
- **NaN values:** 20 cells — all in `Flow Bytes/s`.
- **Rows containing inf or NaN (before dedupe):** 135.
- **Non-numeric cells other than NaN:** 0.
- **Duplicate column name:** `Fwd Header Length` × 2. A reader that renames duplicates (pandas would add a suffix) needs a deliberate choice about which column to keep or how to name them.

## What this means for the project

1. **Accuracy is not a useful headline number here.** Predicting BENIGN for every row would give 98.72% accuracy and catch zero attacks. Use Precision / Recall / F1 / PR-AUC / FPR, per class, plus the confusion matrix.
2. **The rare classes are very small.** Sql Injection has 21 rows (21 after dedupe), so per-class scores for it will be unstable. Options for later (not decided yet): group attack classes, report pooled attack detection, or treat the 21 SQLi rows as a limitation rather than claiming reliable performance.
3. **Cleaning decisions belong in Week 2**, after the split is defined: dedupe first, then handle inf/NaN using training-set statistics only, then build baselines. The test set must not influence feature selection, thresholds or resampling.
4. **This sample is one day-file only.** Results cannot be described as “CICIDS2017 performance” without testing the other files or saying clearly that this is a single-file pilot.

## Next

- Finish Week 1 reading: the CICIDS2017 dataset paper plus two papers on intrusion detection / imbalanced learning.
- Week 2: write the cleaning/evaluation script, define the split, and get logistic regression and random forest baselines.
