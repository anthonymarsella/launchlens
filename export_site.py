#!/usr/bin/env python3
"""Write the public sample site from the reviewed Chicago fixture.

    python3 -B export_site.py

The pages under docs/ are what GitHub Pages serves. Marks stay in the
browser; this script does not publish feedback, charges, or email.
"""
import json
from datetime import date
from pathlib import Path

from prototype import build_report, stage_note

ROOT = Path(__file__).resolve().parent
SAMPLE = ROOT / "fixtures" / "chicago_sample.json"
REVIEWS = ROOT / "fixtures" / "ai_seed_reviews.json"
OUT = ROOT / "docs" / "records.json"
AS_OF = date(2026, 11, 28)


def bucket(status):
    if status == "candidate":
        return "candidates"
    if status.startswith("hold"):
        return "held"
    return "excluded"


def money(value):
    if not value:
        return "Unknown"
    text = str(value)
    return "$" + format(int(text), ",") if text.isdigit() else "$" + text


def main():
    report = build_report(
        json.loads(SAMPLE.read_text()),
        json.loads(REVIEWS.read_text()),
        AS_OF,
    )
    records = []
    for item in report["records"]:
        record = item["record"]
        review = item.get("review") or {}
        records.append({
            "id": record["source_id"],
            "bucket": bucket(item["status"]),
            "status": item["status"].replace("_", " "),
            "issued": record["issued_date"],
            "permit": record["permit_number"],
            "address": record["address"] or "Address incomplete",
            "contractor": ", ".join(record["general_contractor_businesses"]) or "Not named on the permit",
            "milestone": record.get("permit_milestone") or "Unknown",
            "source_status": record["permit_status"],
            "stage": stage_note(record.get("permit_milestone")),
            "description": record["description"],
            "evidence": review.get("evidence") or "",
            "analysis": review.get("analysis") or "",
            "cost": money(record["reported_construction_cost_usd"]),
            "url": record["source_url"],
        })
    payload = {
        "city": "Chicago",
        "window": "Oct 29–Nov 27, 2026",
        "as_of": AS_OF.isoformat(),
        "fetched": 2360,
        "reviewed": len(records),
        "records": records,
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Wrote {OUT} ({len(records)} records)")


if __name__ == "__main__":
    main()
