#!/usr/bin/env python3
"""Print editable scenario calculations. Does not forecast or spend money.
The 570-account profit is locked to prototype.economics so the two files cannot drift.
"""
import json
from pathlib import Path
from decimal import Decimal, ROUND_CEILING
from prototype import economics as steady_state
D=lambda x: Decimal(str(x))

def calculate(c):
    arpa=D(c["starter_price"])*D(c["starter_share"])+D(c["team_price"])*(1-D(c["starter_share"]))
    rates=D(c["payment_rate"])+D(c["billing_rate"])+D(c["commission_rate"])+D(c["refund_bad_debt_rate"])
    before_cac=arpa*(1-rates)-D(c["per_charge"])-D(c["delivery_per_account"])
    contribution=before_cac-D(c["monthly_churn"])*D(c["direct_cac"])
    if contribution<=0: raise ValueError("No finite steady-state path: contribution is nonpositive")
    threshold=int(((D(c["target_monthly_profit"])+D(c["steady_fixed_and_exception"]))/contribution).to_integral_value(rounding=ROUND_CEILING))
    n=D(0); cumulative=D(0); deficit=D(0); liquidity=D(0); target_month=None; ramp=[]
    for month in range(1,61):
        gross=D(c["growth_gross_additions_first_3_months"] if month<=3 else c["growth_gross_additions_next_3_months"] if month<=6 else c["growth_gross_additions_thereafter"])
        n=n*(1-D(c["monthly_churn"]))+gross
        fixed=D(c["pilot_fixed_under_50"] if n<50 else c["fixed_50_to_149"] if n<150 else c["fixed_150_plus"])
        direct=gross*D(c["direct_cac"])
        # Conservative cash test: acquisition, fixed and delivery paid before current-month receipts.
        liquidity=max(liquidity,direct+fixed+n*D(c["delivery_per_account"])-cumulative)
        profit=n*before_cac-fixed-direct
        cumulative+=profit;deficit=max(deficit,-cumulative)
        if target_month is None and profit>=D(c["target_monthly_profit"]):target_month=month
        if month in (1,2,3,4,6,12,24,29,30,36,60):
            ramp.append({"month":month,"expected_accounts":str(n.quantize(D(".01"))),"revenue":str((n*arpa).quantize(D(".01"))),"profit":str(profit.quantize(D(".01")))})
    tax=[]
    for rate in (D(0),D(".20"),D(".30"),D(".40")):
        pre=D(c["target_monthly_profit"])/(1-rate)
        count=int(((pre+D(c["steady_fixed_and_exception"]))/contribution).to_integral_value(rounding=ROUND_CEILING))
        tax.append({"illustrative_effective_tax":str(rate),"required_accounts":count})
    profit_at_570=str((570*contribution-D(c["steady_fixed_and_exception"])).quantize(D(".01")))
    locked=steady_state(570)["pretax_operating_profit"]
    if profit_at_570!=locked:
        raise ValueError(f"Scenario drifted from prototype.economics: {profit_at_570} vs {locked}")
    return {"status":"UNVALIDATED_SCENARIO","arpa":str(arpa),"steady_contribution":str(contribution),
    "steady_threshold_accounts":threshold,"profit_at_570":profit_at_570,
    "paid_growth_target_month":target_month,"max_end_month_cumulative_deficit":str(deficit.quantize(D(".01"))),
    "max_pre_receipt_liquidity_need":str(liquidity.quantize(D(".01"))),"tax_sensitivities":tax,"ramp":ramp,
    "caveats":["No customer acquisition channel is measured.","Paid growth is sensitivity only, outside the default systems-only launch.",
    "Fractional accounts are expected values.","Full monthly billing for new accounts is assumed.",
    "Liquidity convention is specified; payout delays, failed charges, taxes and trials can worsen it.",
    "All inputs must be replaced with actual cohort data."]}

if __name__=="__main__":
    with Path(__file__).with_name("economics.json").open() as f: config=json.load(f)
    print(json.dumps(calculate(config),indent=2))
