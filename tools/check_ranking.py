#!/usr/bin/env python3
"""Check the ranking table: 33 rows, ranks 1 to 33, no gaps."""
import pathlib
import re
import sys

readme = pathlib.Path(__file__).resolve().parent.parent / "README.md"
rows = re.findall(r"^\| (\d+) \|", readme.read_text(), flags=re.M)
ranks = [int(row) for row in rows]
expected = list(range(1, 34))
if ranks != expected:
    print(f"FAIL ranks={ranks}")
    sys.exit(1)
print(f"PASS {len(ranks)} access types, ranks 1 to 33")
