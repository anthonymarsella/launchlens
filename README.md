# LaunchLens — AI business build package
Prepared November 28, 2026. Working name only; domain and trademark availability not checked.

**Recommendation:** build a narrowly focused subscription that turns official commercial construction permits into source-linked project intelligence for post-construction cleaning companies. Start with Chicago city coverage. Sell relevant projects and tracked changes, not promises of available jobs.

**Status:** researched business design, executable data prototype and AI build instructions are complete. The production application, paying demand, autonomous acquisition and $100,000 monthly profit are **not verified or achieved**. This package is a candidate to build and validate, not an income guarantee.

## Start here
1. [Business decision and ranked alternatives](01-decision.md)
2. [Offer, economics and operating model](02-business.md)
3. [Implementation specification](03-build-spec.md)
4. [Acquisition experiment and finished launch copy](04-launch.md)
5. [Verification, attempted approaches and remaining gates](05-verification.md)
6. [Instructions to give the building AI](BUILD_PROMPT.md)
7. [Readable evidence report](evidence/report.html)
8. [Editable economic assumptions](economics.json), [scenario calculator](economics.py), and [source register](SOURCES.md)

## What was actually executed
- Retrieved official Chicago building-permit data for October 29 through November 27 inclusive: **2,360 records**, latest issue date November 26.
- Found **142 broad commercial-keyword matches**. This is not a count of qualified sales leads.
- Inspected the latest 18 matching records. The revised screen publishes **13 candidates**. It removes the IDF/UPS-room job and the rooftop solar job, holds the garage permit that says no work is happening in the retail space, and excludes two express electrical permits by type. Suite 1625, previously held on a demolition quote, is now a candidate. The sample is deliberately small and non-random.
- Implemented normalization, evidence validation, exact-permit deduplication, scope screening, lifecycle checks, conservative abstention, date checks and economic arithmetic.
- Ran **39 automated tests; all passed**. Saved the actual output in [test_run.txt](evidence/test_run.txt).
- Generated a reproducible sample report from source records and the AI seed reviews.
- No prospect messages, subscription purchases, merchant charges, or revenue occurred.
- The reviewed Chicago sample is published as a static site in [docs/](docs/index.html). It is a working preview, not a Providence launch and not a billed product.

## Run the proof
Python 3.13 standard library; no installation or API key is needed for the offline proof. The optional live collector also requires curl.

~~~sh
python3 -B -m unittest -v test_prototype.py
python3 -B prototype.py --input fixtures/chicago_sample.json --reviews fixtures/ai_seed_reviews.json --as-of 2026-11-28
python3 -B economics.py
python3 -B digest_server.py
~~~

The local digest serves the reviewed sample at http://127.0.0.1:8765 . Marks there are stored in evidence/digest_feedback.json.

The phone-ready copy is the static site in [docs/](docs/index.html). GitHub Pages is not on yet. Turn it on once, signed in to GitHub: open the repository Settings, choose Pages, set the source to Deploy from a branch, choose `main` and `/docs`, and save. The address is then https://anthonymarsella.github.io/launchlens/ . Search, switch views, and mark a project; those marks stay in that browser. To change the design, edit docs/styles.css and docs/index.html. To rebuild the cards after the fixture changes, run:

~~~sh
python3 -B export_site.py
~~~

Optional read-only live fetch, which requires network access:
~~~sh
python3 -B fetch_chicago.py --from-date 2026-10-29 --to-date 2026-11-28
~~~
The fetcher outputs only after all pages succeed. It selects business contractor information and strips owner/applicant fields. The saved collector was also tested live: 2360 records, 2360 unique IDs, completed pagination and no retained owner/applicant fields. The initial evidence query used curl; both checks agreed on the count. It is a feasibility utility, not a production change-data-capture implementation.

## The financial target
Hypothetical prices: $149/month for one supported jurisdiction, $499/month for up to five supported jurisdictions and five seats. A 60%/40% mix requires **570 customers** (342 Starter, 228 Team) for **$164,730 revenue and $100,350.82 modeled monthly operating profit before income tax**.

This includes payment/Billing fees, commissions, refunds/bad-debt reserve, delivery, replacement acquisition and a $5,000 fixed/exception allowance. It does not prove those prices, margins or retention. If “net” means after personal/business income taxes, more revenue is required; at a purely illustrative 30% effective tax rate the mathematical threshold is about 800 accounts.

## Budget and autonomy
Start with a $600/month systems allocation, not a requirement to spend the full $5,000. No purchases have been made. Pre-revenue spend must remain below $5,000/month; expansion after revenue must fund itself.

Routine delivery is suited to automation. Fully autonomous acquisition, exceptional support, bank/account ownership and indefinite maintenance are not demonstrated. The included $3,000 exception allowance at scale must not be mistaken for proof of zero human labor.

**Daily processing, daily accrued revenue and daily bank deposits are different.** Monthly recurring revenue divided by 30 is not evidence of money arriving every day.

## What is needed to move beyond this package
A production build, owner-controlled merchant/bank/domain/email/AI accounts, deployment access, source-use terms settled for each enabled jurisdiction, and a bounded live pilot with actual buyers. Owner identity and binding account acceptance cannot be supplied by an AI. Demand can only be resolved by customers paying and renewing.

The next approval should concern a concrete deployment and its bounded recurring costs after the AI builds and tests it. No additional business-idea brainstorming is needed before the Chicago feasibility and paid-demand gates are resolved.
