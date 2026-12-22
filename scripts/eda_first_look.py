#!/usr/bin/env python3
"""First-look EDA for one CICIDS2017 CSV file.

Standard library only. Run from anywhere in the repository:

    python scripts/eda_first_look.py

Reads:
    data/raw/Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv
Writes:
    results/eda_summary.json
    results/label_counts.csv
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "raw" / "Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv"
OUT_DIR = ROOT / "results"


def clean_label(value: str) -> str:
    """Make the damaged dash in the raw Web Attack labels readable."""
    return value.replace("\ufffd", "-").strip()


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)

    sha = hashlib.sha256()
    with INPUT.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            sha.update(chunk)

    with INPUT.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        header = [h.strip() for h in next(reader)]
        if "Label" not in header:
            raise ValueError("No 'Label' column found")
        label_idx = header.index("Label")
        col_count = len(header)

        name_counts = Counter(header)
        duplicate_columns = {name: c for name, c in name_counts.items() if c > 1}

        label_counts = Counter()
        unique_label_counts = Counter()
        seen = set()
        duplicate_rows = 0
        wrong_width_rows = 0

        empty_cells = Counter()
        inf_cells = Counter()
        nan_cells = Counter()
        nonnumeric_cells = Counter()
        rows_with_nonfinite = 0

        for row in reader:
            if not row:
                continue
            if len(row) != col_count:
                wrong_width_rows += 1
                continue

            label = row[label_idx]
            label_counts[label] += 1

            key = tuple(row)
            if key in seen:
                duplicate_rows += 1
            else:
                seen.add(key)
                unique_label_counts[clean_label(label)] += 1

            row_nonfinite = False
            for j, value in enumerate(row):
                if j == label_idx:
                    continue
                text = value.strip()
                if text == "":
                    empty_cells[header[j]] += 1
                    continue
                try:
                    number = float(text)
                except ValueError:
                    nonnumeric_cells[header[j]] += 1
                    continue
                if math.isinf(number):
                    inf_cells[header[j]] += 1
                    row_nonfinite = True
                elif math.isnan(number):
                    nan_cells[header[j]] += 1
                    row_nonfinite = True

            if row_nonfinite:
                rows_with_nonfinite += 1

    total_rows = sum(label_counts.values())
    unique_rows = len(seen)

    labels = []
    for raw_label, count in label_counts.most_common():
        label = clean_label(raw_label)
        labels.append(
            {
                "label": label,
                "label_raw": raw_label,
                "count": count,
                "percent": round(100 * count / total_rows, 4),
                "unique_count": unique_label_counts.get(label, 0),
                "unique_percent": round(100 * unique_label_counts.get(label, 0) / unique_rows, 4),
            }
        )

    def nonzero(counter: Counter) -> dict:
        return {name: int(count) for name, count in sorted(counter.items()) if count}

    summary = {
        "dataset": "CICIDS2017 (CIC-IDS-2017), MachineLearningCSV",
        "file": INPUT.name,
        "file_bytes": INPUT.stat().st_size,
        "sha256": sha.hexdigest(),
        "generated_on": date.today().isoformat(),
        "rows": total_rows,
        "columns": col_count,
        "unique_column_names": len(name_counts),
        "duplicate_column_names": duplicate_columns,
        "wrong_width_rows": wrong_width_rows,
        "duplicate_rows": duplicate_rows,
        "duplicate_rows_percent": round(100 * duplicate_rows / total_rows, 4),
        "unique_rows": unique_rows,
        "labels": labels,
        "all_benign_accuracy_percent": round(
            100 * label_counts.get("BENIGN", 0) / total_rows, 4
        ),
        "empty_cells_total": sum(empty_cells.values()),
        "empty_cells_by_column": nonzero(empty_cells),
        "inf_cells_total": sum(inf_cells.values()),
        "inf_cells_by_column": nonzero(inf_cells),
        "nan_cells_total": sum(nan_cells.values()),
        "nan_cells_by_column": nonzero(nan_cells),
        "nonnumeric_cells_total": sum(nonnumeric_cells.values()),
        "nonnumeric_cells_by_column": nonzero(nonnumeric_cells),
        "rows_with_inf_or_nan": rows_with_nonfinite,
        "notes": [
            "Label strings in the raw CSV contain U+FFFD where a dash was lost; "
            "'label' replaces U+FFFD with '-' for readability, 'label_raw' is the raw string.",
            "Counts are for this one file only, not the whole CICIDS2017 dataset.",
        ],
    }

    with (OUT_DIR / "eda_summary.json").open("w", encoding="utf-8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    with (OUT_DIR / "label_counts.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            ["label", "count", "percent", "unique_count", "unique_percent", "label_raw"]
        )
        for item in labels:
            writer.writerow(
                [
                    item["label"],
                    item["count"],
                    item["percent"],
                    item["unique_count"],
                    item["unique_percent"],
                    item["label_raw"],
                ]
            )

    print(f"rows: {total_rows}")
    print(f"columns: {col_count} (unique names: {len(name_counts)})")
    print(f"duplicate rows: {duplicate_rows} ({summary['duplicate_rows_percent']}%)")
    for item in labels:
        print(
            f"{item['label']}: {item['count']} ({item['percent']}%), "
            f"unique: {item['unique_count']}"
        )
    print(f"empty cells: {summary['empty_cells_total']}")
    print(f"inf cells: {summary['inf_cells_by_column']}")
    print(f"NaN cells: {summary['nan_cells_by_column']}")
    print(f"rows with inf/NaN: {rows_with_nonfinite}")
    print(f"wrote {OUT_DIR / 'eda_summary.json'}")
    print(f"wrote {OUT_DIR / 'label_counts.csv'}")


if __name__ == "__main__":
    main()
