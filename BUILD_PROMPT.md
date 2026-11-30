# Give this to the building AI

You are building LaunchLens in this repository. Read README.md, 01-decision.md, 02-business.md, 03-build-spec.md, 04-launch.md, 05-verification.md and SOURCES.md before implementation.

Implement the product in 03-build-spec.md. Do not replace it with a landing page, mock dashboard or plan. Use the existing Python prototype as regression evidence, not a finished backend. Preserve the distinction between source facts, AI interpretation, unverified demand and actual earnings.

Work in milestones A–H first. Produce an executable Django application with locked dependencies, migrations, local Docker setup, a worker, daily jobs, tenant isolation, source/version history, strict model integration, budget caps, opt-in delivery and Stripe TEST-mode billing. Implement the required customer journey and failure states. Do not enable Team purchasing until five jurisdiction adapters are genuinely ready.

Use current official provider documentation and record the versions/prices selected. Never embed API secrets in files. Keep live sends, charges, paid service creation and public publication disabled until the exact preview, service costs and authorization are available. Do not ask the owner to approve an abstract plan before building the reviewable implementation.

Do not claim production completeness while these are absent:
- live source ingestion/reconciliation tests;
- source-use terms resolved for enabled datasets;
- real model calls evaluated against an independently checked benchmark;
- all tenant/billing/delivery/budget/outage acceptance cases;
- deployment and rollback artifacts;
- working trial-to-TEST-checkout-to-delivery flow.

Run the existing tests and add the meaningful production cases in 03-build-spec.md. A synthetic fixture is not a real customer, model quality benchmark or payment receipt. The seed reviews were generated in the planning chat; do not pass them off as independently labeled ground truth.

After the preview passes, present the concrete deployment diff, bill of services, missing owner credentials and acceptance results. Ask only for the missing final actions needed to publish/run. The user approved a maximum $5,000 monthly pre-revenue risk budget, not blanket purchases or messages to third parties; default systems allocation is $600/month. Budget increases, binding accounts and external communications require their applicable authorization.

After authorized launch, run the bounded paid-demand and 30-day autonomy experiment. Keep an intervention log and report actual collected revenue, refunds, all costs, cash balance, support interventions and cohort retention. Do not mark the $100,000 net/month goal achieved based on a forecast, MRR/30 or a simulated payment.

If demand, timing or data rights fail, follow the recorded pivot/stop gates. Return the exact failure and remaining requirement rather than inventing success.
