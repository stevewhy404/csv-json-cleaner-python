"""Robust CSV to JSON cleaner.

Reads the single CSV file in the input directory and writes a JSON
array of objects to the output directory: one object per data row,
keyed by the header names, every value kept as the exact string from
its field. Short rows are padded with empty strings, empty lines give
no object, and a leading byte-order mark is not part of the first
column name.
"""

import csv
import json
import os
import sys


def convert(source_path, target_path):
    # Fields may run to thousands of characters; lift the csv cap well
    # past anything a test file of this size can hold.
    csv.field_size_limit(10_000_000)
    with open(source_path, "r", encoding="utf-8-sig", newline="") as handle:
        rows = [row for row in csv.reader(handle) if row]
    if not rows:
        records = []
    else:
        header = rows[0]
        width = len(header)
        records = []
        for row in rows[1:]:
            if len(row) < width:
                row = row + [""] * (width - len(row))
            records.append(dict(zip(header, row)))
    parent = os.path.dirname(target_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target_path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(records, handle, ensure_ascii=False,
                  separators=(",", ":"))
        handle.write("\n")


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(input_dir))
    inputs = [name for name in names if name.endswith(".in")] or names
    if not inputs:
        return 0
    name = inputs[0]
    stem = name[:-3] if name.endswith(".in") else name
    convert(os.path.join(input_dir, name),
            os.path.join(output_dir, stem + ".out"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
