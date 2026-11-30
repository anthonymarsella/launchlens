#!/usr/bin/env python3
"""LaunchLens feasibility prototype. Standard library only. No sends, billing or model calls.
AI review fixtures were authored in this chat from source text; they are NOT live model output.
Run: python3 -B prototype.py --input fixtures/chicago_sample.json --reviews fixtures/ai_seed_reviews.json --as-of 2026-11-28
For live source: python3 -B fetch_chicago.py --from-date YYYY-MM-DD --to-date YYYY-MM-DD | python3 -B prototype.py --input - --as-of YYYY-MM-DD
Unreviewed records are held. Production build is specified separately.
"""
import argparse, hashlib, json, re, sys
from datetime import date, datetime, timezone, timedelta
from decimal import Decimal, InvalidOperation
from urllib.parse import quote, urlencode

ALLOWED_TYPES = {"PERMIT - RENOVATION/ALTERATION", "PERMIT - NEW CONSTRUCTION"}
AI_KEYS = {"source_id", "label", "evidence", "analysis", "timing", "buying_intent"}
LABELS = {"candidate", "not_relevant", "needs_review"}
INACTIVE_STATES = {"CANCELLED", "CANCELED", "REVOKED", "WITHDRAWN", "VOID", "EXPIRED"}
# Status values observed on ydr8-5enu for issue dates 2026-10-29 through 2026-11-27.
KNOWN_OPEN_STATUSES = {"ACTIVE", "COMPLETE", "PHASED PERMITTING"}
DATASET_PAGE = "https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu"
FITOUT = re.compile(r"TENANT (BUILD|FIT|IMPROV)|FIT-?OUT|BUILD-?OUT")

def portal_url(permit_number):
    """Human page for one permit. The JSON API stays on source_api_url."""
    if not re.fullmatch(r"[A-Za-z0-9-]{1,40}", str(permit_number or "")):
        return DATASET_PAGE
    query = f"SELECT * WHERE `permit_` = '{permit_number}'"
    return DATASET_PAGE + "/explore/query/" + quote(query, safe="") + "/page/filter"

def scope_screen(description):
    """Deterministic rejects for patterns a flattering quote can hide. Not a relevance model."""
    text = description.upper()
    if ("SOLAR PV" in text or "SOLAR PANEL" in text) and not FITOUT.search(text):
        return "exclude_scope_solar"
    if re.search(r"\b(IDF|MDF)\b", text) and re.search(r"\bUPS\b", text) and not FITOUT.search(text):
        return "exclude_scope_technical_room"
    if re.search(r"NO WORK TO [A-Z ,/&-]{0,80}(RETAIL|TENANT|COMMERCIAL)", text):
        return "hold_scope_conflict"
    return None

def stage_note(milestone):
    text = (milestone or "").upper()
    if not text:
        return "Source milestone is missing. The issue date is only when the permit was issued."
    if text in {"FINAL INSPECTION", "POST CONSTRUCTION FILING", "COMPLETE"}:
        return "Source milestone is late-stage. That is closer to a final clean, and it still does not mean a cleaning subcontract is open."
    if "FEE DUE" in text:
        return "Source milestone is permit issuance. Post-construction cleaning is often much later."
    if "INSPECTION" in text:
        return "Source milestone says inspections are underway. The date of a final clean is unknown."
    return "Source milestone is shown as published. It is not a completion date or a hiring signal."

def decimal_or_none(value):
    try:
        result = Decimal(str(value))
        return result if result.is_finite() and result >= 0 else None
    except (InvalidOperation, ValueError):
        return None

def normalize(row):
    if not isinstance(row, dict) or not row.get("id") or not row.get("permit_"):
        raise ValueError("Missing source identity")
    issued = date.fromisoformat(str(row.get("issue_date", ""))[:10])
    description = str(row.get("work_description", "")).strip()
    if not description or len(description) > 20000:
        raise ValueError("Missing or oversized work description")
    names = []
    for c in row.get("contractor_businesses", []):
        if isinstance(c,dict) and "GENERAL CONTRACTOR" in str(c.get("role", "")).upper() and c.get("name"):
            names.append(str(c["name"]).strip())
    for i in range(1, 16):
        if "GENERAL CONTRACTOR" in str(row.get(f"contact_{i}_type", "")).upper() and row.get(f"contact_{i}_name"):
            names.append(str(row[f"contact_{i}_name"]).strip())
    parts = [str(row.get(k) or "").strip() for k in ("street_number","street_direction","street_name")]
    address = " ".join(part for part in parts if part)
    address_complete = bool(parts[0] and parts[2])
    source_id = str(row["id"])
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", source_id):
        raise ValueError("Invalid source identity")
    value = decimal_or_none(row.get("reported_cost"))
    record = {
        "source": "chicago:ydr8-5enu", "source_id": source_id,
        "permit_number": str(row["permit_"]), "issued_date": issued.isoformat(),
        "permit_type": str(row.get("permit_type", "")).replace("–","-"),
        "description": description, "address": address, "address_complete": address_complete,
        "permit_status": str(row.get("permit_status") or "").strip().upper() or "UNKNOWN",
        "permit_milestone": str(row.get("permit_milestone") or "").strip() or None,
        "general_contractor_businesses": sorted(set(names)),
        "reported_construction_cost_usd": str(value) if value is not None else None,
        "source_url": portal_url(str(row["permit_"])),
        "source_api_url": "https://data.cityofchicago.org/resource/ydr8-5enu.json?" + urlencode({"id":source_id}),
    }
    record["version_hash"] = hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()
    return record

def prefilter(record, as_of):
    age = (as_of - date.fromisoformat(record["issued_date"])).days
    if age < 0:
        return "hold_future_date"
    if age > 30:
        return "exclude_outside_window"
    if record["permit_type"] not in ALLOWED_TYPES:
        return "exclude_permit_type"
    milestone = (record.get("permit_milestone") or "").upper()
    if record["permit_status"] in INACTIVE_STATES or milestone in INACTIVE_STATES:
        return "exclude_inactive_status"
    if record["permit_status"] != "UNKNOWN" and record["permit_status"] not in KNOWN_OPEN_STATUSES:
        return "hold_unknown_status"
    if not record["address_complete"]:
        return "hold_missing_address"
    screened = scope_screen(record["description"])
    if screened:
        return screened
    return "requires_ai_review"

def validate_ai(record, review):
    """Structural/provenance validation, NOT semantic truth verification."""
    if not isinstance(review,dict) or set(review) != AI_KEYS:
        raise ValueError("Unexpected AI schema")
    if any(not isinstance(value,str) for value in review.values()):
        raise ValueError("AI values must be strings")
    if review["source_id"] != record["source_id"] or review["label"] not in LABELS:
        raise ValueError("AI identity or label mismatch")
    if not (8 <= len(review["evidence"]) <= 500) or review["evidence"] not in record["description"]:
        raise ValueError("AI evidence must be an exact source substring")
    if not (1 <= len(review["analysis"]) <= 600):
        raise ValueError("AI analysis length invalid")
    if review["timing"] != "unknown" or review["buying_intent"] != "unknown":
        raise ValueError("Permit alone cannot establish timing or buying intent")
    return dict(review)

def build_report(rows, reviews, as_of):
    if not isinstance(rows,list) or not isinstance(reviews,list):
        raise ValueError("Inputs must be arrays")
    review_map = {}
    duplicate_reviews = set()
    for review in reviews:
        if not isinstance(review,dict):
            continue
        identity = review.get("source_id")
        if identity in review_map:
            duplicate_reviews.add(identity)
        review_map[identity] = review
    records, conflicts, quarantined = {}, set(), []
    for row in rows:
        try:
            record = normalize(row)
        except (ValueError, TypeError) as exc:
            quarantined.append({"reason": str(exc)})
            continue
        key = (record["source"],record["source_id"])
        if key in records and records[key]["version_hash"] != record["version_hash"]:
            conflicts.add(key)
        records[key] = record
    results = []
    for key, record in records.items():
        gate = prefilter(record, as_of)
        item = {"record": record, "status": gate, "review": None}
        if key in conflicts:
            item["status"] = "hold_conflicting_source_versions"
        elif record["source_id"] in duplicate_reviews:
            item["status"] = "hold_duplicate_ai_reviews"
        elif gate == "requires_ai_review":
            if record["source_id"] not in review_map:
                item["status"] = "hold_no_ai_review"
            else:
                try:
                    item["review"] = validate_ai(record, review_map[record["source_id"]])
                    item["status"] = {"candidate":"candidate","not_relevant":"excluded_by_ai","needs_review":"hold_uncertain"}[item["review"]["label"]]
                except ValueError as exc:
                    item["status"] = "hold_invalid_ai_review"
                    item["reason"] = str(exc)
        results.append(item)
    counts = {}
    for item in results:
        counts[item["status"]] = counts.get(item["status"],0)+1
    return {
        "as_of": as_of.isoformat(), "mode":"offline_feasibility_prototype",
        "input_rows":len(rows),"unique_permit_records":len(records),
        "counts":counts,"quarantined":quarantined,"records":results,
        "limits":["No live model API call was made.","AI source quotations are mechanically checked; semantic accuracy is not proven.",
                  "Candidate means relevant to review, not verified buying intent.","Exact permit deduplication only; cross-permit project grouping is not implemented.",
                  "Only Chicago city records are covered, not the Chicago metropolitan area."]
    }

def source_is_fresh(last_success, now, max_hours=36):
    if last_success.tzinfo is None or now.tzinfo is None:
        raise ValueError("Timezone-aware timestamps required")
    delta=now-last_success
    return timedelta(0) <= delta <= timedelta(hours=max_hours)

def safe_csv_cell(value):
    value = "" if value is None else str(value)
    if value.lstrip().startswith(("=","+","-","@")) or value.startswith(("\t","\r","\n")):
        return "'" + value
    return value

def economics(customers, starter_share=Decimal("0.6"), fixed=Decimal("5000"),
              price_starter=Decimal("149"), price_team=Decimal("499"),
              churn=Decimal("0.05"), direct_cac=Decimal("300"), commission=Decimal("0.20")):
    n = Decimal(str(customers))
    if n < 0 or not Decimal("0") <= starter_share <= Decimal("1") or not Decimal("0") <= churn <= Decimal("1"):
        raise ValueError("Invalid economic inputs")
    price = starter_share*price_starter + (1-starter_share)*price_team
    revenue = n*price
    payments = revenue*Decimal("0.036")+n*Decimal("0.30")
    reserves = revenue*Decimal("0.03")
    commissions = revenue*commission
    delivery = n*Decimal("12")
    replacements = n*churn*direct_cac
    profit = revenue-payments-reserves-commissions-delivery-replacements-fixed
    return {k: str(v.quantize(Decimal("0.01"))) for k,v in {
        "customers":n,"blended_price":price,"revenue":revenue,"payments_and_billing":payments,
        "refund_bad_debt_reserve":reserves,"partner_commission":commissions,"delivery":delivery,
        "replacement_acquisition":replacements,"fixed_and_exception_allowance":fixed,
        "pretax_operating_profit":profit}.items()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",default="fixtures/chicago_sample.json")
    p.add_argument("--reviews")
    p.add_argument("--as-of",required=True)
    args=p.parse_args()
    if args.input=="-":
        rows=json.load(sys.stdin)
    else:
        with open(args.input) as f: rows=json.load(f)
    reviews=[]
    if args.reviews:
        with open(args.reviews) as f: reviews=json.load(f)
    output=build_report(rows,reviews,date.fromisoformat(args.as_of))
    output["scenario_570_customers"]=economics(570)
    print(json.dumps(output,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
