#!/usr/bin/env python3
"""Asset/expense (IT-10B / IT-10BB) reconciliation for the NBR e-return.

Mirrors the portal's Assets & Liabilities "Summary" and computes the cash-in-hand
balancing figure that makes Difference = 0.

Usage:
    python3 wealth_reconcile.py input.json

Input JSON (BDT):
{
  "opening_net_wealth": 3000000,          # last year's closing net wealth (filed return)
  "income_shown": 1500000,                 # portal: Income shown in the return (net of Part-2 donation)
  "exempt_income": 1200000,                # portal: Tax exempted income and allowances
  "other_receipts": {"insurance_claim": 50000},
  "annual_living_expense_incl_tax": 1800000,  # Expenditure page "Total amount of expense and tax"
  "other_outflows": {"gifts_with_tin": 0, "losses": 0},
  "assets_noncash": {"bank_a": 500000, "sanchayapatra": 500000, "gold": 200000},
  "liabilities": {"credit_card": 100000},
  "cash_in_hand": null                     # null -> compute the balancing figure
}
"""
from __future__ import annotations

import json
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from tax_calc import bdt  # noqa: E402


def reconcile(d: dict) -> dict:
    receipts = sum(d.get("other_receipts", {}).values())
    source = d["income_shown"] + d["exempt_income"] + receipts
    other_out = sum(d.get("other_outflows", {}).values())
    living = d["annual_living_expense_incl_tax"]
    noncash = sum(d.get("assets_noncash", {}).values())
    liab = sum(d.get("liabilities", {}).values())

    # Required closing net wealth so that Difference = 0
    required_closing_nw = d["opening_net_wealth"] + source - living - other_out
    balancing_cash = required_closing_nw + liab - noncash

    cash = d.get("cash_in_hand")
    if cash is None:
        cash = balancing_cash
    gross = noncash + cash
    net = gross - liab
    change = net - d["opening_net_wealth"]
    total_out = change + living + other_out
    return {
        "gross_wealth": gross,
        "total_liabilities": liab,
        "net_wealth": net,
        "opening_net_wealth": d["opening_net_wealth"],
        "change_in_net_wealth": change,
        "other_fund_outflow": living + other_out,
        "total_fund_outflow": total_out,
        "source_of_fund": source,
        "difference": source - total_out,
        "cash_in_hand_used": cash,
        "balancing_cash_in_hand": balancing_cash,
    }


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 1
    with open(argv[1], encoding="utf-8") as fh:
        r = reconcile(json.load(fh))
    for k, v in r.items():
        print(f"{k.replace('_', ' ').capitalize():<28} {bdt(round(v)):>14}")
    if r["balancing_cash_in_hand"] < 0:
        print("WARNING: balancing cash is negative — expenses or assets exceed sources; re-check.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
