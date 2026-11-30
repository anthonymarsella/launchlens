# Verification and iteration record
Prepared November 28, 2026. Status words distinguish observed results from plans.

## Criteria
| User criterion | Result | Evidence / missing proof |
|---|---|---|
| At least five distinct approaches, including an unconventional one | PASS | Seven ranked approaches in 01-decision.md |
| A specific business ready for an AI to implement | DESIGN PACKAGE COMPLETE | Buyer, offer, pricing hypotheses, sources, model contract, architecture, schema, workflows, copy, budget and acceptance tests supplied |
| Real work beyond an outline | PASS, LIMITED SCOPE | Live official API retrieval, source sample, executable prototype, 39 test cases and recalculated economics |
| Built entirely using AI | IMPLEMENTATION IS SUITABLE; NOT YET BUILT | AI produced the package and prototype; production app and service integrations remain work |
| Fully autonomous operation | NOT VERIFIED | No 30-day live run; acquisition and exceptional operations remain unproved |
| $100,000 net/month | NOT ACHIEVED | 570-account pretax scenario only; no customers or receipts |
| Money every single day | NOT VERIFIED; NO GUARANTEE | Daily processing does not establish daily charges, deposits or profit |
| At most $5,000/month before revenue | DESIGN FITS | Default systems allocation $600; no provider purchase made; actual build bills still need confirmation |
| No fake success | PASS | Fixtures, actual tests, hypothetical economics and missing validations labeled separately |

## What ran
The live read queried Chicago's official ydr8-5enu dataset using an issued-date range [2026-10-29, 2026-11-28), ordered by issue_date descending and ID ascending, limit 5,000. It returned **2,360** records, below that one-page query limit. Latest source issue date: **2026-11-26**. Public data access was successful after running the network fetch outside the read-only/network sandbox with approval.

Broad keyword pattern: restaurant, retail, office, warehouse, hotel, school, commercial, tenant build, tenant finish. It returned **142** matches. This can both miss relevant projects and include irrelevant ones.

The first 18 matching records were retained, excluding owner/applicant fields. The assistant classified them from source text. The revised executable report contains:
- 13 candidate records, including suite 1625 at 200 W Madison, which an earlier seed held because its quote started at “partial demolition”;
- one IDF/UPS-room record screened out even if a review calls the office address relevant;
- one rooftop-solar record screened out;
- two express electrical permits excluded by permit type;
- one garage permit held because the description says no work is occurring in the retail space.

The seed labels are AI-authored and not independently adjudicated. Therefore **no precision, recall, success rate or lead-conversion rate is claimed**. A candidate is a possible prospect to research, not a verified opportunity to bid.

The raw and derived artifacts are fixtures/chicago_sample.json, fixtures/ai_seed_reviews.json, evidence/live_query.json and evidence/prototype_report.json. The evidence query records the exact endpoint/parameters.

## Tests
39 standard-library unittest cases passed. See evidence/test_run.txt. These verify behavior around:
- duplicate source records and conflicting versions;
- duplicate AI reviews;
- absent identity and missing AI output;
- future/stale issue dates and irrelevant permit type;
- fabricated quotation, wrong source ID, unsupported timing/intent and unexpected AI action fields;
- owner-field exclusion and missing-contractor behavior;
- invalid, negative and nonfinite reported values;
- stable/changing content hashes;
- different permits at the same address;
- unknown status values, cancelled milestones, and known ACTIVE status;
- IDF/UPS-room and solar scope screens, including a candidate label that cannot override the screen;
- a “no work to retail space” hold, and tenant finish work that stays eligible for review;
- lowercase general-contractor roles;
- a human City explore link plus the separate JSON API URL;
- agreement between economics.json and the steady-state function;
- spreadsheet formula injection;
- successful-fetch freshness including future/naive timestamps;
- contribution arithmetic, target boundary and negative/zero customers.

They do **not** prove semantic model accuracy, general prompt-injection resistance, billing correctness, successful email delivery, tenant security or source uptime. Those are production acceptance cases in 03-build-spec.md.

## Attempts and revisions
| Attempt | What failed or remained weak | Change made |
|---|---|---|
| Generic AI receptionist | Mature low-price competitors; custom routing and human exceptions | Ranked lower; no unsupported “zero maintenance” promise |
| Generic federal bid alerts | Free/low-price alternatives and keyed source maintenance | Reframed toward a narrower source-linked business outcome |
| Generic website monitoring | Existing AI browser/change features | Rejected clone; retained specialized SKU sentinel as a separate alternative |
| Raw permit emails at premium price | Direct $99/month competitor | Added scoped relevance, source evidence, version tracking and team workflow; prices remain unvalidated |
| Broad commercial keyword filtering | Solar, minor electrical and “no work to retail” false positives | Added negative examples, conservative AI review and abstention |
| Merge projects by address | Different suites/floors could be separate jobs | Exact permit dedup only in prototype; evidence-based relation model in build |
| Extrapolate $149 Chicago plan to $100k profit | Required customer count rises dramatically | Exposed dependence on real multi-jurisdiction Team adoption |
| Use only replacement CAC during growth | Understates acquisition spending | Separate steady-state and gross-addition growth calculations |
| Treat $100k as after-tax automatically | Tax rate/account structure unknown | Explicit pretax label and after-tax sensitivities |
| Call 30-day keyword count “daily qualified leads” | Non-random sample, holidays, relevance/timing unknown | Publish observed counts with clear scope; no daily minimum |
| Assume public data means unrestricted resale | Source terms need exact review | Source-use gate in registry; no live commercial publication |
| Shell-only network fetch in restricted sandbox | DNS resolution failed | Approved network fetch succeeded; no fabricated retrieval claim |

## Gates before live launch
1. **Source-use:** retain exact source terms, required attribution/disclaimer, usage constraints and owner acceptance where required. City data is not assumed federal public domain. Do not enable paid output until settled.
2. **Data relevance:** 200-record stratified independently checked benchmark; measure false negatives as well as positives; confirm at least 30 relevant distinct projects/month in pilot geography.
3. **Timing/value:** at least five actual buyers confirm whether permitted projects are still useful for the work they pursue. Record “already hired” rates.
4. **Production:** end-to-end TEST billing and delivery, real model integration, cost controls, tenancy, restore and outage acceptance cases all pass.
5. **Demand:** five independent paid $149 pilots without bespoke service; Team tier validated separately.
6. **Retention:** first renewal evidence, ongoing engagement and churn measured. A five-customer cohort is directional only.
7. **Distribution:** measured qualified visits/trials/paid conversions and fully loaded CAC from at least one repeatable channel.
8. **Autonomy:** 30-day log, zero unplanned human interventions under the literal requirement; otherwise report the actual intervention count.
9. **Income:** actual collected revenue less all expenses, refunds, fees, labor and applicable income taxes meets the user's interpretation of net. A simulation cannot pass this gate.

## True limits of this result
No strategy can certify a future $100,000 monthly profit or a profit every calendar day merely from research and code. Prospects must choose to buy and renew. Owner-controlled banking/identity, binding account acceptance and live commercial testing remain external inputs.

Closest working result: a build specification with a runnable, tested proof that real permit data can become a traceable shortlist. It is not an operating autonomous business.

If the owner wants no recurring human exceptions at all, any such exception fails acceptance; do not quietly rename that “fully autonomous.” The $3,000 expense allowance acknowledges risk but does not solve that requirement.

## Late checks
An additional competitor advertises cheaper city-data access; this is recorded in 01-decision.md, and the price gate stays unpassed. Source access is not the hardest remaining problem; willingness to pay and repeatable acquisition are.

The City-hosted TIF application exposes data terms describing derivative applications, required notices, termination rights and indemnity. That is primary evidence of these conditions, but it is not a substitute for confirming the exact terms attached to the building-permit feed. The general portal terms URL returned access errors during this session. See evidence/source-use-review.md.

Independent review reproduced a null-address bug, then the implementation was corrected to normalize nulls and require street number/name. Four regression tests now cover missing/partial addresses, explicit inactive status and unknown status. Permit status/milestone are added to live fetch and content versions. Unknown lifecycle state is not labeled active. A live Python fetch also exposed an empty local certificate store; loading the OS CA bundle did not resolve the chain in this environment. The collector now uses installed system curl for HTTPS with certificate verification enabled, rather than disabling verification. Optional application tokens are passed through stdin, not command-line arguments.

Final live collector check: {"rows": 2360, "unique_ids": 2360, "latest": "2026-11-26T00:00:00.000", "owner_fields": 0, "status_fields_present": 2105}. Three paginated requests completed with verified TLS and no repeated IDs. This verifies the current window, not a 30-day uptime history. The earlier Python-TLS failure log is retained as an iteration record; it does not describe the final transport.

## Prototype revision — November 29, 2026
A review of the seed found two label errors. Permit 101088798 (233 S Wacker) is new IDF and UPS rooms, so it is screened out of the candidate feed. Permit 101091013 (200 W Madison, suite 1625) is a tenant alteration with new finishes, so it is a candidate. The sample fixture now carries the status and milestone observed for those 18 rows on November 29: all 18 were ACTIVE, with milestones from permit issuance through inspections. Customer links open the City explore page for the permit number. `python3 -B digest_server.py` serves the local digest on 127.0.0.1:8765. That server does not send email, charge a card, or publish the product.
