#!/usr/bin/env python3
"""Summarise a CSV file: group rows by one column and total/average a numeric column.

Usage:
    python report.py sample_sales.csv --group region --value amount
    python report.py sample_sales.csv --group product --value amount --markdown report.md
"""
import argparse
import csv
from collections import defaultdict


def summarise(path, group_col, value_col):
    """Return {group: {"count": n, "total": x, "average": x}} for the CSV at 'path'."""
    totals = defaultdict(lambda: {"count": 0, "total": 0.0})
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for column in (group_col, value_col):
            if column not in (reader.fieldnames or []):
                raise SystemExit(f"Column '{column}' not found. Available: {', '.join(reader.fieldnames or [])}")
        for row in reader:
            try:
                value = float(row[value_col])
            except ValueError:
                continue  # skip rows with a missing or non-numeric value
            entry = totals[row[group_col]]
            entry["count"] += 1
            entry["total"] += value
    for entry in totals.values():
        entry["average"] = entry["total"] / entry["count"]
    return dict(totals)


def to_markdown(summary, group_col, value_col):
    lines = [f"| {group_col} | rows | total {value_col} | average |", "|---|---:|---:|---:|"]
    for group, e in sorted(summary.items(), key=lambda kv: -kv[1]["total"]):
        lines.append(f"| {group} | {e['count']} | {e['total']:.2f} | {e['average']:.2f} |")
    grand = sum(e["total"] for e in summary.values())
    lines.append(f"| **All** | {sum(e['count'] for e in summary.values())} | **{grand:.2f}** | |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_file")
    parser.add_argument("--group", required=True, help="column to group by")
    parser.add_argument("--value", required=True, help="numeric column to total")
    parser.add_argument("--markdown", help="also write the table to this .md file")
    args = parser.parse_args()
    table = to_markdown(summarise(args.csv_file, args.group, args.value), args.group, args.value)
    print(table)
    if args.markdown:
        with open(args.markdown, "w", encoding="utf-8") as out:
            out.write(table + "\n")
        print(f"\nSaved to {args.markdown}")


if __name__ == "__main__":
    main()
