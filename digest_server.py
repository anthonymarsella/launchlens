#!/usr/bin/env python3
"""Local LaunchLens digest. No billing, email, model calls, or public deployment.

    python3 -B digest_server.py

Then open http://127.0.0.1:8765
Feedback is stored in evidence/digest_feedback.json on this machine.
"""
import json
from datetime import date, datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from prototype import build_report, stage_note

ROOT = Path(__file__).resolve().parent
SAMPLE = ROOT / "fixtures" / "chicago_sample.json"
REVIEWS = ROOT / "fixtures" / "ai_seed_reviews.json"
FEEDBACK = ROOT / "evidence" / "digest_feedback.json"
AS_OF = date(2026, 11, 28)
HOST = "127.0.0.1"
PORT = 8765
LABELS = {
    "useful": "Useful",
    "irrelevant": "Irrelevant",
    "already_hired": "Already hired",
    "outcome_unknown": "Outcome unknown",
}

def load_report():
    rows = json.loads(SAMPLE.read_text())
    reviews = json.loads(REVIEWS.read_text())
    return build_report(rows, reviews, AS_OF)

def load_feedback():
    if not FEEDBACK.exists():
        return {}
    data = json.loads(FEEDBACK.read_text())
    return data if isinstance(data, dict) else {}

def save_feedback(data):
    FEEDBACK.parent.mkdir(exist_ok=True)
    temporary = FEEDBACK.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n")
    temporary.replace(FEEDBACK)

def bucket(status):
    if status == "candidate":
        return "candidates"
    if status.startswith("hold"):
        return "held"
    return "excluded"

def money(value):
    if not value:
        return "Unknown"
    return "$" + format(int(value), ",") if str(value).isdigit() else "$" + str(value)

def esc(value):
    return ("" if value is None else str(value)).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def render(report, feedback, view):
    counts = {}
    for item in report["records"]:
        group = bucket(item["status"])
        counts[group] = counts.get(group, 0) + 1
    shown = [item for item in report["records"] if view == "all" or bucket(item["status"]) == view]
    shown.sort(key=lambda item: (item["record"]["issued_date"], item["record"]["source_id"]), reverse=True)
    cards = "\n".join(card(item, feedback, view) for item in shown) or "<p class='empty'>Nothing in this view.</p>"
    nav = []
    for key, label in (("candidates", "Worth a closer look"), ("held", "Held"), ("excluded", "Screened out"), ("all", "All 18")):
        current = " aria-current='page'" if key == view else ""
        nav.append(f"<a href='/?view={key}'{current}>{label} <span>{counts.get(key, len(report['records']) if key=='all' else 0)}</span></a>")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LaunchLens prototype</title>
<style>
:root {{ color-scheme: light; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #f3f1ea; color: #1c2421; font: 16px/1.5 "Iowan Old Style", Palatino, Georgia, serif; }}
main {{ max-width: 920px; margin: auto; padding: 40px 20px 80px; }}
header {{ border-bottom: 1px solid #cfc6b8; padding-bottom: 22px; margin-bottom: 22px; }}
.eyebrow {{ font: 700 12px/1.4 ui-sans-serif, system-ui, sans-serif; letter-spacing: .14em; text-transform: uppercase; color: #6d624f; }}
h1 {{ font-size: clamp(36px, 6vw, 58px); line-height: 1; letter-spacing: -.03em; margin: 8px 0 12px; }}
p {{ margin: 8px 0; }}
.banner {{ background: #fff8e8; border: 1px solid #e4d3a1; padding: 14px 16px; }}
nav {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 22px 0; }}
nav a {{ font: 600 14px/1 ui-sans-serif, system-ui, sans-serif; color: #1c2421; text-decoration: none; border: 1px solid #cfc6b8; background: white; padding: 10px 12px; }}
nav a[aria-current] {{ background: #1c2421; color: white; border-color: #1c2421; }}
nav span {{ opacity: .7; }}
article {{ background: white; border: 1px solid #ddd4c6; padding: 22px; margin: 0 0 16px; }}
.meta {{ font: 600 13px/1.4 ui-sans-serif, system-ui, sans-serif; color: #6d624f; }}
h2 {{ font-size: 28px; margin: 6px 0 8px; }}
.stage {{ background: #eef3ef; padding: 10px 12px; }}
blockquote {{ margin: 12px 0; padding-left: 12px; border-left: 3px solid #b9c7b4; }}
.description {{ white-space: pre-wrap; font-size: 15px; }}
a {{ color: #0f6b4c; }}
form {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }}
button {{ font: 600 14px/1 ui-sans-serif, system-ui, sans-serif; border: 1px solid #1c2421; background: white; padding: 10px 12px; cursor: pointer; }}
button[aria-pressed="true"] {{ background: #1c2421; color: white; }}
.empty {{ background: white; border: 1px solid #ddd4c6; padding: 22px; }}
footer {{ margin-top: 28px; font-size: 13px; color: #6d624f; }}
</style></head><body><main>
<header>
<div class="eyebrow">Chicago city · sample window Oct 29–Nov 27, 2026</div>
<h1>Projects worth a closer look.</h1>
<p>Official permit text, the named general contractor, and a bounded note on why the record was kept. Issue date is not a cleaning date.</p>
</header>
<div class="banner"><b>Local prototype.</b> These are 18 reviewed records from a fetched window of 2,360 permits, not today's live feed. Nothing is billed, emailed, or published. A candidate is a project to research, not an open cleaning contract.</div>
<nav>{''.join(nav)}</nav>
{cards}
<footer>
<p>Source: <a href="https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu">City of Chicago building permits</a>. Modified for a private feasibility exercise. Not an official City product. Commercial source-use terms are still unresolved.</p>
</footer>
</main></body></html>"""

def card(item, feedback, view):
    record = item["record"]
    review = item.get("review") or {}
    identity = record["source_id"]
    chosen = feedback.get(identity, {}).get("label")
    contractors = ", ".join(record["general_contractor_businesses"]) or "Not named on the permit"
    buttons = []
    for key, label in LABELS.items():
        pressed = "true" if chosen == key else "false"
        buttons.append(
            f"<button name='label' value='{key}' aria-pressed='{pressed}'>{label}</button>"
        )
    interpretation = ""
    if review:
        interpretation = (
            f"<blockquote>{esc(review.get('evidence'))}</blockquote>"
            f"<p>{esc(review.get('analysis'))}</p>"
            f"<p class='meta'>Timing: unknown. Buying intent: unknown.</p>"
        )
    return f"""<article id="p-{esc(identity)}">
<p class="meta">{esc(record['issued_date'])} · Permit {esc(record['permit_number'])} · {esc(item['status'].replace('_', ' '))}</p>
<h2>{esc(record['address']) or 'Address incomplete'}</h2>
<p><b>General contractor:</b> {esc(contractors)}</p>
<p class="stage"><b>Milestone:</b> {esc(record.get('permit_milestone') or 'Unknown')} · <b>Source status:</b> {esc(record['permit_status'])}<br>{esc(stage_note(record.get('permit_milestone')))}</p>
<p class="description">{esc(record['description'])}</p>
{interpretation}
<p class="meta">Reported construction cost: {esc(money(record['reported_construction_cost_usd']))}. This is not a cleaning contract value.</p>
<p><a href="{esc(record['source_url'])}">Open the City record</a></p>
<form method="post" action="/feedback">
<input type="hidden" name="source_id" value="{esc(identity)}">
<input type="hidden" name="view" value="{esc(view)}">
{''.join(buttons)}
</form>
</article>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        view = parse_qs(urlparse(self.path).query).get("view", ["candidates"])[0]
        if view not in {"candidates", "held", "excluded", "all"}:
            view = "candidates"
        body = render(load_report(), load_feedback(), view).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if urlparse(self.path).path != "/feedback":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", "0"))
        form = parse_qs(self.rfile.read(length).decode())
        source_id = form.get("source_id", [""])[0]
        label = form.get("label", [""])[0]
        view = form.get("view", ["candidates"])[0]
        if view not in {"candidates", "held", "excluded", "all"}:
            view = "candidates"
        known = {item["record"]["source_id"] for item in load_report()["records"]}
        if source_id in known and label in LABELS:
            feedback = load_feedback()
            feedback[source_id] = {"label": label, "updated_at": datetime.now(timezone.utc).isoformat()}
            save_feedback(feedback)
        self.send_response(303)
        self.send_header("Location", f"/?view={view}#p-{source_id}")
        self.end_headers()

    def log_message(self, fmt, *args):
        print(f"[digest] {self.address_string()} {fmt % args}")

def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"LaunchLens prototype at http://{HOST}:{PORT}")
    server.serve_forever()

if __name__ == "__main__":
    main()
