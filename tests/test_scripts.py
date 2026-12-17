"""Run: python3 -m unittest discover -s tests -v"""
import json
import os
import sys
import unittest

HERE = os.path.dirname(__file__)
SCRIPTS = os.path.join(HERE, "..", "skills", "bd-income-tax-return", "scripts")
EXAMPLES = os.path.join(HERE, "..", "skills", "bd-income-tax-return", "examples")
sys.path.insert(0, SCRIPTS)

from tax_calc import compute, slab_tax, bdt, DEFAULT_RULES  # noqa: E402
from wealth_reconcile import reconcile  # noqa: E402


class TaxCalcTests(unittest.TestCase):
    def test_threshold_zero_tax(self):
        self.assertEqual(slab_tax(400000, DEFAULT_RULES), 0)

    def test_slabs(self):
        # 13,00,000: 3L@10% + 4L@15% + 2L@20% = 30,000 + 60,000 + 40,000
        self.assertAlmostEqual(slab_tax(1300000, DEFAULT_RULES), 130000)
        # 40,00,000: 30k + 60k + 100k + 20L@25% (5L) + 4L@30% (1.2L)
        self.assertAlmostEqual(slab_tax(4000000, DEFAULT_RULES), 30000 + 60000 + 100000 + 500000 + 120000)

    def test_salary_exemption_cap(self):
        r = compute({"gross_salary": 1800000})
        self.assertEqual(r["salary_exempt"], 500000)       # 1/3 = 6L > cap
        r = compute({"gross_salary": 900000})
        self.assertEqual(r["salary_exempt"], 300000)       # 1/3 below cap

    def test_rebate_and_payable(self):
        r = compute({"gross_salary": 1800000, "allowable_investment": 300000,
                     "tds": {"salary": 100000}})
        self.assertEqual(r["net_total_income"], 1300000)
        self.assertEqual(r["gross_tax"], 130000)
        self.assertEqual(r["rebate"], 30000)               # 10% of 3L < 3% of 13L (39,000)
        self.assertEqual(r["net_tax"], 100000)
        self.assertEqual(r["net_payable"], 0)

    def test_part2_donation_reduces_income(self):
        a = compute({"gross_salary": 1800000})
        b = compute({"gross_salary": 1800000, "part2_donations": 20000})
        self.assertEqual(a["net_total_income"] - b["net_total_income"], 20000)
        self.assertEqual(a["gross_tax"] - b["gross_tax"], 4000)  # 20% marginal band

    def test_minimum_tax(self):
        r = compute({"gross_salary": 660000, "allowable_investment": 500000})
        self.assertEqual(r["net_tax"], 5000)

    def test_example_file(self):
        with open(os.path.join(EXAMPLES, "tax_input.example.json")) as fh:
            r = compute(json.load(fh))
        self.assertEqual(r["net_total_income"], 1332000)

    def test_bdt_format(self):
        self.assertEqual(bdt(1234567), "12,34,567")
        self.assertEqual(bdt(999), "999")


class WealthTests(unittest.TestCase):
    def test_balancing_cash_gives_zero_difference(self):
        with open(os.path.join(EXAMPLES, "wealth_input.example.json")) as fh:
            r = reconcile(json.load(fh))
        self.assertEqual(r["difference"], 0)
        self.assertEqual(r["cash_in_hand_used"], r["balancing_cash_in_hand"])


if __name__ == "__main__":
    unittest.main()
