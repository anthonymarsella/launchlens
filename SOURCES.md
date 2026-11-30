# Source register
Research checked November 27–28, 2026. Public prices and policies may change. These sources establish features, prices or data access, not this business's future demand or earnings.

| Source | Supports | Does not establish |
|---|---|---|
| [Chicago building permits](https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu) and [API](https://data.cityofchicago.org/resource/ydr8-5enu.json) | Live source rows used in proof | Buying intent, complete metro coverage or unrestricted reuse |
| [Chicago Data Terms](https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html) | Governing terms location; access attempts documented separately | A claim of blanket commercial clearance |
| [NYC approved permits](https://data.cityofnewyork.us/d/rbx6-tga4) | Candidate second-source dataset, with exclusions | Implemented or tested second adapter |
| [Austin issued permits](https://data.austintexas.gov/Building-and-Development/Issued-Construction-Permits/3syk-w9eu) | Candidate expansion source | Implemented or tested third adapter |
| [Socrata consumer API](https://dev.socrata.com/consumers/getting-started) and [app tokens](https://dev.socrata.com/docs/app-tokens.html) | Read API, token/throttling behavior | Guaranteed unlimited access or SLA |
| [Shovels pricing](https://www.shovels.ai/pricing) | Commercial permit-data category and competing prices | Our willingness-to-pay, resale entitlement or market size |
| [Shovels terms](https://www.shovels.ai/terms) | Standard reuse limitations | Right to build a competing feed from its standard subscription |
| [Permit Alerts Austin](https://permitalertsdaily.com/permits/austin) | Direct low-price alert competition | Independently audited customer count or conversions |
| [HigherGov pricing](https://www.highergov.com/pricing/) | Government-opportunity competitor | Our demand |
| [SAM official API](https://open.gsa.gov/api/get-opportunities-public-api/) | Keyed procurement-data access and cadence | Fully unattended credential lifecycle |
| [Visualping pricing](https://visualping.io/pricing) | Monitoring competition | A differentiated business by cloning features |
| [Oh Dear AI monitoring](https://ohdear.app/features/ai-monitoring) | Existing AI browser-flow functionality | Demand for our monitor |
| [Smith.ai pricing](https://smith.ai/pricing/ai-receptionist) | Receptionist price competition | Zero human exception handling |
| [Parsio pricing](https://parsio.io/pricing/) | Existing extraction alternatives | A particular ERP workflow's demand |
| [Gumroad pricing](https://gumroad.com/pricing) | Digital-product platform fees | Free customer acquisition |
| [Printful pricing](https://www.printful.com/pricing) | Outsourced production model | Profitable unit economics after marketing/returns |
| [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies) | Restrictions on scaled low-value content | Guaranteed SEO traffic for original content |
| [YouTube monetization policies](https://support.google.com/youtube/answer/1311392) | Repetitive/mass-produced content restrictions | Guaranteed channel monetization |
| [Stripe pricing](https://stripe.com/pricing?locale=en-US) and [Billing](https://stripe.com/billing/pricing) | US card and recurring-billing rate assumptions | Every customer's final processing cost |
| [Stripe payouts](https://docs.stripe.com/payouts) | Settlement/payout timing | Daily guaranteed bank deposits |
| [Stripe webhooks](https://docs.stripe.com/webhooks) | Integration reference to consult during build | This package implementing billing |
| [Render](https://render.com/pricing) and [Resend](https://resend.com/pricing) | Candidate service providers | Quoted fixed $600 production bill |
| [Django supported versions](https://www.djangoproject.com/download/) | Framework maintenance reference | A pinned production dependency set |
| [Structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs) | Strict JSON implementation reference | Semantic truth of model output |

Local evidence:
- evidence/live_query.json: exact query, observed counts and sanitized sample.
- evidence/prototype_report.json: deterministic run over the 18 source rows and chat-created reviews.
- evidence/test_run.txt: actual 39-case test output.
- evidence/economics_output.json: recalculated scenarios; assumptions, not financial performance.

Additional checks: [GISGP Chicago offer](https://gisgp.com/us-building-permits/chicago) supports additional price competition (search-indexed; direct open failed). [City-hosted TIF data terms](https://webapps1.chicago.gov/ChicagoTif/disclaimer.html) show derivative-use conditions on an official City application, not definitive permit-feed licence clearance.
