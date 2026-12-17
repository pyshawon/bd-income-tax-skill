#!/usr/bin/env python3
"""Keyword categoriser for parsed bank transactions.

Usage:
    python3 categorize_outflows.py rules.json transactions.csv > categorized.csv

transactions.csv needs at least: date, description, and either amount or debit/credit.
rules.json: an ordered list; first matching rule wins:
    [{"category": "medical", "patterns": ["HOSPITAL", "PHARMA", "DIAGNOSTIC"]}, ...]
Patterns are case-insensitive regular expressions.

A per-category summary (count, total) is printed to stderr. Always review the
output by hand — keywords are a first pass, not a decision.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict


def load_rules(path: str):
    with open(path, encoding="utf-8") as fh:
        rules = json.load(fh)
    return [(r["category"], [re.compile(p, re.I) for p in r["patterns"]]) for r in rules]


def amount_of(row: dict) -> float:
    for key in ("amount", "debit", "withdrawal", "out"):
        if row.get(key) not in (None, ""):
            return float(str(row[key]).replace(",", ""))
    return 0.0


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 1
    rules = load_rules(argv[1])
    with open(argv[2], newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    summary = defaultdict(lambda: [0, 0.0])
    out = csv.DictWriter(sys.stdout, fieldnames=list(rows[0].keys()) + ["category"] if rows else ["category"])
    out.writeheader()
    for row in rows:
        desc = row.get("description", "")
        cat = "uncategorized"
        for name, pats in rules:
            if any(p.search(desc) for p in pats):
                cat = name
                break
        row["category"] = cat
        out.writerow(row)
        summary[cat][0] += 1
        summary[cat][1] += amount_of(row)
    for cat, (n, total) in sorted(summary.items(), key=lambda kv: -kv[1][1]):
        print(f"{cat:32s} {n:5d} {total:16,.2f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
