#!/usr/bin/env python3
"""Bangladesh individual income tax calculator — tax year 2026-27 defaults.

Reproduces the NBR e-return "Tax & Payment" computation for a resident individual
(general category) so you can check numbers before filling the portal.

Usage:
    python3 tax_calc.py input.json          # prints a breakdown table
    python3 tax_calc.py input.json --json   # machine-readable output

Input JSON (all amounts in BDT; omit what doesn't apply):
{
  "gross_salary": 1800000,
  "other_taxable_income": {"sanchayapatra_profit": 40000, "bank_interest": 2000},
  "part2_donations": 10000,            # 6th Sch. Part-2 (e.g. As-Sunnah) — deducted from income
  "allowable_investment": 300000,      # rebate base (e.g. new Sanchayapatra up to 5 lakh)
  "exempt_income": {"freelancing_ites": 0},
  "tds": {"salary": 100000, "sanchayapatra": 2000, "bank": 300},
  "advance_tax": 0,
  "refund_adjustment": 0,
  "tax_paid_with_return": 0,
  "rules": { ... optional overrides of DEFAULT_RULES ... }
}

Rules change every Finance Act — verify DEFAULT_RULES for the year you file.
This is an aid, not tax advice.
"""
from __future__ import annotations

import json
import sys
from decimal import Decimal, ROUND_HALF_UP

DEFAULT_RULES = {
    "tax_year": "2026-27",
    "threshold": 400000,
    # (band width, rate); None width = remainder
    "slabs": [[300000, 0.10], [400000, 0.15], [500000, 0.20], [2000000, 0.25], [None, 0.30]],
    "salary_exemption_fraction": 1 / 3,
    "salary_exemption_cap": 500000,
    "rebate_income_rate": 0.03,
    "rebate_investment_rate": 0.10,
    "rebate_cap": 750000,
    "minimum_tax": 5000,  # Dhaka/Chattogram city corporations
}


def rnd(x: float) -> int:
    """Round half up to whole taka (portal behaviour)."""
    return int(Decimal(str(x)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def slab_tax(income: float, rules: dict) -> float:
    remaining = max(0.0, income - rules["threshold"])
    tax = 0.0
    for width, rate in rules["slabs"]:
        if remaining <= 0:
            break
        band = remaining if width is None else min(remaining, width)
        tax += band * rate
        remaining -= band
    return tax


def compute(data: dict) -> dict:
    rules = {**DEFAULT_RULES, **data.get("rules", {})}
    gross_salary = float(data.get("gross_salary", 0))
    salary_exempt = min(gross_salary * rules["salary_exemption_fraction"], rules["salary_exemption_cap"])
    salary_exempt = rnd(salary_exempt)
    taxable_salary = gross_salary - salary_exempt

    other = {k: float(v) for k, v in data.get("other_taxable_income", {}).items()}
    other_total = sum(other.values())
    donation = float(data.get("part2_donations", 0))
    net_total_income = rnd(taxable_salary + other_total - donation)

    gross_tax = rnd(slab_tax(net_total_income, rules))
    investment = float(data.get("allowable_investment", 0))
    rebate_candidates = {
        "3% of taxable income": rnd(net_total_income * rules["rebate_income_rate"]),
        "10% of investment": rnd(investment * rules["rebate_investment_rate"]),
        "cap": rules["rebate_cap"],
    }
    rebate = min(rebate_candidates.values()) if investment > 0 else 0
    tax_after_rebate = max(gross_tax - rebate, 0)
    minimum_tax = rules["minimum_tax"] if net_total_income > rules["threshold"] else 0
    net_tax = max(tax_after_rebate, minimum_tax)

    tds = {k: float(v) for k, v in data.get("tds", {}).items()}
    payments = (sum(tds.values()) + float(data.get("advance_tax", 0))
                + float(data.get("refund_adjustment", 0)) + float(data.get("tax_paid_with_return", 0)))
    payments = rnd(payments)
    balance = net_tax - payments

    exempt = {k: float(v) for k, v in data.get("exempt_income", {}).items()}
    return {
        "tax_year": rules["tax_year"],
        "gross_salary": rnd(gross_salary),
        "salary_exempt": salary_exempt,
        "taxable_salary": rnd(taxable_salary),
        "other_taxable_income": {k: rnd(v) for k, v in other.items()},
        "part2_donation_deduction": -rnd(donation),
        "net_total_income": net_total_income,
        "exempt_income_total": rnd(salary_exempt + sum(exempt.values())),
        "gross_tax": gross_tax,
        "rebate_candidates": rebate_candidates,
        "rebate": rebate,
        "tax_after_rebate": tax_after_rebate,
        "minimum_tax": minimum_tax,
        "net_tax": net_tax,
        "payments_and_adjustments": payments,
        "net_payable": max(balance, 0),
        "refundable": max(-balance, 0),
    }


def bdt(n: int) -> str:
    """Format with Bangladeshi digit grouping (12,34,567)."""
    s = str(abs(int(n)))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts + [tail])
    return ("-" if n < 0 else "") + s


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 1
    with open(argv[1], encoding="utf-8") as fh:
        result = compute(json.load(fh))
    if "--json" in argv:
        print(json.dumps(result, indent=2))
        return 0
    rows = [
        ("Gross salary", result["gross_salary"]),
        ("Salary exemption", -result["salary_exempt"]),
        ("Taxable salary", result["taxable_salary"]),
        *[(f"  + {k}", v) for k, v in result["other_taxable_income"].items()],
        ("Part-2 donation", result["part2_donation_deduction"]),
        ("Net total income", result["net_total_income"]),
        ("Gross tax", result["gross_tax"]),
        ("Rebate", -result["rebate"]),
        ("Tax after rebate", result["tax_after_rebate"]),
        ("Minimum tax", result["minimum_tax"]),
        ("Net tax", result["net_tax"]),
        ("Payments & adjustments", -result["payments_and_adjustments"]),
        ("NET PAYABLE", result["net_payable"]),
        ("Refundable", result["refundable"]),
    ]
    width = max(len(r[0]) for r in rows)
    print(f"Tax year {result['tax_year']}")
    for label, value in rows:
        print(f"{label:<{width}}  {bdt(value):>12}")
    print("Rebate candidates:", {k: bdt(v) for k, v in result["rebate_candidates"].items()})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
