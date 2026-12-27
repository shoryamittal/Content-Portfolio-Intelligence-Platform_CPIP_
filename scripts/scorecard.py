"""Summarise title-level portfolio returns without loading the CSV into memory."""
import argparse
import csv
import json
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

SAMPLE = Path(__file__).resolve().parents[1] / "data/analytics/content_performance_scorecard.csv"


def summarize(source, group="genre_name"):
    rows = csv.DictReader(source, strict=True)
    fields = (group, "total_investment", "total_revenue")
    for field in fields:
        if (rows.fieldnames or []).count(field) != 1:
            raise ValueError(f"Expected exactly one {field} column")

    totals = defaultdict(lambda: [0, Decimal(0), Decimal(0)])
    for row in rows:
        label = (row[group] or "").strip()
        if not label or None in row or None in row.values():
            raise ValueError(f"Line {rows.line_num}: missing group or uneven columns")
        try:
            cost = Decimal(row["total_investment"])
            sales = Decimal(row["total_revenue"])
        except InvalidOperation as exc:
            raise ValueError(f"Line {rows.line_num}: invalid amount") from exc
        if not cost.is_finite() or not sales.is_finite() or cost < 0:
            raise ValueError(f"Line {rows.line_num}: non-finite amount or negative investment")
        bucket = totals[label]
        bucket[0] += 1
        bucket[1] += cost
        bucket[2] += sales

    return [
        {group: label, "titles": count, "investment": str(round(cost, 2)), "revenue": str(round(sales, 2)),
         "roi_percent": str(round((sales - cost) * 100 / cost, 2)) if cost else None}
        for label, (count, cost, sales) in sorted(totals.items())
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, default=SAMPLE)
    parser.add_argument("--group", choices=["genre_name", "content_type", "language"],
                        default="genre_name")
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            print(json.dumps(summarize(source, args.group), indent=2, ensure_ascii=False))
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
