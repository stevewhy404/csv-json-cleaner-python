# Robust CSV to JSON Cleaner in Python

[![make.fun · u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd](https://make.fun/badge/u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd.svg)](https://make.fun/bounty/u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd)
[![rank](https://make.fun/badge/u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd/stevewhy404/csv-json-cleaner-python/rank.svg)](https://make.fun/bounty/u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd)
[![reward](https://make.fun/badge/u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd/stevewhy404/csv-json-cleaner-python/reward.svg)](https://make.fun/bounty/u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-robust-csv-to-json-cleaner-in-python-850e79cd)

Offline Python program that turns a CSV file into a JSON array of
objects, one per data row, keyed by the header names. Every value
stays the exact string from its field: quoted commas, doubled quotes
and line breaks are undone, spaces and tabs are never trimmed, short
rows are padded with empty strings, empty lines give no object, and
a leading byte-order mark is dropped from the first column name.

## Run it

Run as `python3 -P -s main.py`; it reads the single `.in` file in
`$MAKEFUN_INPUT_DIR` (default `/input`) and writes the matching
`.out` file to `$MAKEFUN_OUTPUT_DIR` (default `/output`). Standard
library only, no network.
