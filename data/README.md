# Data

Datasets are **not** committed to this repository. Put raw files in `data/raw/` and derived files in `data/processed/`; both are ignored by git.

## Current sample — CICIDS2017 (downloaded 2026-12-22)

- **Dataset:** CICIDS2017 (CIC-IDS-2017), labelled network-flow features produced with CICFlowMeter.
- **Provider:** Canadian Institute for Cybersecurity, University of New Brunswick.
- **Official page:** <https://www.unb.ca/cic/datasets/ids-2017.html> (its download link goes through a form).
- **Where this copy came from:** the unofficial Hugging Face mirror [`bencorn/CICIDS2017`](https://huggingface.co/datasets/bencorn/CICIDS2017), file `csvs/MachineLearningCSV.zip`. Only one CSV entry was extracted from the zip; the rest of the archive was not downloaded.
- **Local path (ignored by git):** `data/raw/Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv`
- **Size:** 52,023,263 bytes; 170,366 rows; 79 columns.
- **SHA-256:** `d67066211fb1689c78406f1506f4c44704ecb92088353d5c96d96d6474eb819d` (the extracted CSV).
- **Scope:** one of the eight CICIDS2017 day-files — the Thursday morning web-attacks capture. It is a small first sample, not the whole dataset.

### Citation and terms

The official dataset page asks users to cite the accompanying paper:

Iman Sharafaldin, Arash Habibi Lashkari, and Ali A. Ghorbani, “Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization”, ICISSP 2018.

The data belongs to its providers and is not redistributed from this repository. Check the official page for current terms. Because this copy came from an unofficial mirror, compare a future official download against the SHA-256 above.

### Known issues in this sample

See `results/eda_summary.md` and `results/eda_summary.json` for the numbers.

- 6,066 exact duplicate rows; duplicate rows need to be removed before splitting.
- 135 rows contain inf/NaN in `Flow Bytes/s` or `Flow Packets/s`.
- `Fwd Header Length` occurs as two columns with the same name.
- Web Attack labels contain U+FFFD where a dash is missing.
- Severe class imbalance: BENIGN is 98.72% of rows; Sql Injection has only 21 rows.

### Later candidate

- **UNSW-NB15** — UNSW Canberra: <https://research.unsw.edu.au/projects/unsw-nb15-dataset> (the page was unavailable on 2026-12-22 during a planned shutdown; check again later). Not downloaded yet.

Do not redistribute the raw data through this repository. Publish code, derived tables, figures, and instructions to obtain the data from the provider.
