# Offer, economics and operations

## Product
Working name: LaunchLens. Promise: “Find commercial projects worth reviewing for your next contractor relationship.”

A daily email and dashboard show new and changed projects, why each appears relevant, the original permit text, issue date, source link and named general contractor when provided. Every card states that construction timing and an available cleaning subcontract are unknown unless separately sourced.

Reported construction cost is displayed as a source field only. It is not cleaning revenue, contract value available to the subscriber, or a measure of buying intent. No invented phone numbers, email addresses, completion estimates, guaranteed job wins or exclusive leads.

## Price hypotheses
| Plan | Monthly price | Entitlement | Launch condition |
|---|---:|---|---|
| Starter | $149 | One supported jurisdiction, one user, digest, saved projects, CSV | Chicago source/legal/relevance gates pass |
| Team | $499 | Up to five supported jurisdictions, five users, saved filters, team notes and signed webhooks | At least five adapters pass; do not sell nonexistent coverage |

Use a seven-day no-card trial showing source-linked examples. Trial starts only after email verification and selecting an actually available jurisdiction. No automatic charges without an explicitly chosen paid subscription. Monthly cancellation through the billing portal. Draft refund offer: first payment refundable within 14 days, once per business, with duplicate/refund protection; verify economics before publishing.

No founding-price discount in the first paid-demand test: the point is to test $149 willingness to pay. Five paid pilots are directional evidence, not proof of market size. Team pricing and the 40% Team mix require a separate pilot.

## Economics: scenario, not forecast
At 570 customers, with 342 Starter and 228 Team:
| Item | Monthly USD |
|---|---:|
| Revenue | 164,730.00 |
| Partner commission, 20% of all revenue | (32,946.00) |
| Payments + Billing, 3.6% + $0.30 per account | (6,101.28) |
| Refund/bad-debt reserve, 3% | (4,941.90) |
| Delivery, $12/account | (6,840.00) |
| Replacement acquisition: 5% churn × $300 CAC | (8,550.00) |
| Infrastructure/admin fixed allowance | (2,000.00) |
| Exception/support allowance | (3,000.00) |
| **Pretax operating profit** | **100,350.82** |

Payment/Billing assumptions use Stripe US domestic-card standard pricing and pay-as-you-go Billing. International cards, conversion, tax tooling and disputes can add costs; actual invoices replace estimates. [Payments](https://stripe.com/pricing?locale=en-US) · [Billing](https://stripe.com/billing/pricing)

Commission is intentionally charged on all revenue, even though not every customer may be partner-sourced. The $300 CAC is a separate direct acquisition expense, not the commission again. Replace these conservative placeholder assumptions with cohort data.

Model formula:
~~~text
ARPA = .60 ×149 + .40 ×499 = 289
Contribution/account = 289 ×(1−.20−.036−.03)−.30−12−(.05×300) =184.826
Monthly steady-state operating profit =184.826 × active_accounts−5000
~~~

Steady-state means acquisition only replaces churn. During growth, charge CAC on **every** gross new customer instead. Do not add the replacement allowance a second time.

| Changed assumption | Accounts needed for $100k pretax operating profit |
|---|---:|
| All accounts $149 Starter | 1,280 |
| 20% Team / $219 ARPA | 787 |
| 30% Team / $254 ARPA | 660 |
| 40% Team / $289 ARPA | 569 modeled; 570 exact mix |
| 50% Team / $324 ARPA | 499 |
| Baseline mix, 8% churn | 598 |

Thus the Team mix is material, not cosmetic. A Chicago-only $149 product cannot claim the 570-account economics. At 5% monthly churn, approximately 54% of a starting cohort remains after one year. About 29 customers/month must be replaced at the 570-account level.

The $3,000 exception allowance is included so the economics do not assume every problem disappears. If spent on human labor, strict full autonomy fails. All AI/platform support consumption must also be measured; the allowance is not a staffing plan disguised as automation.

“Net” after income tax is unresolved. With an illustrative effective rate of 30%, the model needs about 800 blended accounts for $100,000 after-tax profit. This is sensitivity arithmetic, not an estimate of the owner's actual tax rate. Sales tax collected for remittance is excluded from revenue.

## Budget
Pre-revenue systems allocation, estimates/caps rather than provider quotes:
| Category | Monthly allocation |
|---|---:|
| AI coding/analysis subscriptions | $200 |
| Production AI extraction/classification | $100 |
| App, worker, database | $100 |
| Opt-in email delivery | $30 |
| Backups/storage | $20 |
| Monitoring | $25 |
| Domain allocation | $5 |
| Contingency | $120 |
| **Pilot total** | **$600** |

The $5,000 maximum is a ceiling, not a spending objective. No goods, paid lead lists or advertising are required for the default pilot, and none have been purchased. At scale, expenses can exceed $5,000/month only when receipts fund them under an approved operating budget.

Use provider caps plus a transactional application spend ledger. Reserve worst-case cost before each AI call; release reservation after actual use. Stop noncritical work at 80% of a category cap, stop model calls at 100%, retain factual cached results with timestamps. Never auto-upgrade a plan, increase a budget or buy inventory.

Budget references for implementation choices: [Render](https://render.com/pricing), [Resend](https://resend.com/pricing). Confirm selected SKU prices when building; the allowances above are not quotations.

## Customer acquisition
Default: useful source-linked examples, a functional free sample tool, explicit email opt-in, self-service trial/checkout, and partners paid only from collected net subscription revenue. Recruitment, qualified traffic and conversion are currently unproven. No SEO-rank or autonomous-sales claim is justified.

For scale arithmetic only, 40 monthly additions would require 2,000 qualified monthly visitors if 10% start a trial and 20% of trials pay. These rates are hypotheses. With 20 additions/month and 5% churn, the ceiling is 400 accounts, below the baseline $100k profit target.

Paid-growth sensitivity is in economics.py. A hypothetical ramp of 10 additions/month for three months, 20 for three, then 40 reaches $100k growth-month pretax profit around month 30. It assumes immediate full-month payment and unproven $300 direct CAC. It is **not the authorized/default systems-only plan**. Early working-capital need can exceed $5,000 depending on when expenses and receipts occur. No revenue date is promised.

## Market size hurdle
At 10% adoption, 570 accounts require 5,700 qualified businesses. Thirty jurisdictions would average 190 qualified prospects per jurisdiction before deduplicating regional companies. These are required counts, not verified TAM.

The Team tier can create overlapping delivery entitlements. No exclusivity is promised. Do not claim 570 paying cleaning companies are attainable until a deduplicated buyer census and actual conversion evidence support it.

## What “daily” means
The collector and delivery scheduler run daily. Some days will contain no relevant new projects. A status email may report that honestly.

Recurring subscriptions create service revenue over time, but successful charges and deposits are uneven. Stripe's standard payouts use business-day schedules and initial settlement can take time. Monthly profit / 30 is an average, not guaranteed daily cash. [Payouts](https://docs.stripe.com/payouts)

## Automation scope
Automatic in the intended build: ingestion, normalization, bounded AI classification, matching, evidence checking, email/CSV/webhook delivery, onboarding, subscription events, permitted refunds, opt-out, dunning, fixed-policy support and health monitoring.

Unproved or owner-dependent: finding a repeatable acquisition channel; identity and bank setup; accepting binding provider/source terms; legal/account disputes; ambiguous refunds; source migrations that defeat tests; and demand/retention. The system must stop or quarantine exceptions instead of fabricating a resolution. Thirty days without an unplanned human intervention is an acceptance test, not a current result.
