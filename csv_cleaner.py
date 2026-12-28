#!/usr/bin/env python3
"""
CSV Cleaner — free tool by Muhammad Ahtisham Irfan.

Cleans messy CSV files: trims whitespace, removes duplicate rows,
drops empty rows (and optionally empty columns), and normalizes
headers (lowercase, spaces -> underscores). Prints a summary report.

Usage:
    python3 csv_cleaner.py messy.csv
    python3 csv_cleaner.py messy.csv -o clean.csv --drop-empty-cols
    python3 csv_cleaner.py messy.csv --keep-headers

Python 3, standard library only. No installation needed.
"""

import argparse
import csv
import re
import sys
from pathlib import Path


def normalize_header(name: str, index: int) -> str:
    name = name.strip().lower()
    name = re.sub(r"[^a-z0-9]+", "_", name).strip("_")
    return name or f"column_{index + 1}"


def clean(rows, drop_empty_cols=False, keep_headers=False):
    """Return (cleaned_rows, stats dict). First row is treated as header."""
    stats = {"input_rows": 0, "empty_removed": 0, "duplicates_removed": 0,
             "empty_cols_removed": 0, "output_rows": 0}
    if not rows:
        return [], stats

    header = [c.strip() for c in rows[0]]
    width = max(len(r) for r in rows)
    header += [""] * (width - len(header))
    if not keep_headers:
        seen = {}
        normalized = []
        for i, h in enumerate(header):
            base = normalize_header(h, i)
            # de-duplicate repeated header names: name, name_2, ...
            seen[base] = seen.get(base, 0) + 1
            normalized.append(base if seen[base] == 1 else f"{base}_{seen[base]}")
        header = normalized

    body = []
    seen_rows = set()
    for raw in rows[1:]:
        stats["input_rows"] += 1
        row = [c.strip() for c in raw] + [""] * (width - len(raw))
        if all(c == "" for c in row):
            stats["empty_removed"] += 1
            continue
        key = tuple(row)
        if key in seen_rows:
            stats["duplicates_removed"] += 1
            continue
        seen_rows.add(key)
        body.append(row)

    if drop_empty_cols and body:
        keep = [i for i in range(width) if any(r[i] for r in body)]
        stats["empty_cols_removed"] = width - len(keep)
        header = [header[i] for i in keep]
        body = [[r[i] for i in keep] for r in body]

    stats["output_rows"] = len(body)
    return [header] + body, stats


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Clean a messy CSV: trim spaces, remove duplicates and empty rows.")
    parser.add_argument("input", help="Path to the messy CSV file")
    parser.add_argument("-o", "--output",
                        help="Output path (default: <name>_cleaned.csv)")
    parser.add_argument("--drop-empty-cols", action="store_true",
                        help="Also drop columns that are completely empty")
    parser.add_argument("--keep-headers", action="store_true",
                        help="Keep original header names instead of normalizing")
    args = parser.parse_args(argv)

    src = Path(args.input)
    if not src.is_file():
        print(f"Error: file not found: {src}", file=sys.stderr)
        return 1
    out = Path(args.output) if args.output else src.with_name(src.stem + "_cleaned.csv")

    with src.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))

    cleaned, stats = clean(rows, args.drop_empty_cols, args.keep_headers)
    if not cleaned:
        print("Error: the CSV appears to be empty.", file=sys.stderr)
        return 1

    with out.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(cleaned)

    print(f"Cleaned CSV written to: {out}")
    print(f"  Data rows in:        {stats['input_rows']}")
    print(f"  Empty rows removed:  {stats['empty_removed']}")
    print(f"  Duplicates removed:  {stats['duplicates_removed']}")
    if args.drop_empty_cols:
        print(f"  Empty cols removed:  {stats['empty_cols_removed']}")
    print(f"  Data rows out:       {stats['output_rows']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
