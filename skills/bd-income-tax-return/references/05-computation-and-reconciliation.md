# Phase 4: Computation and Wealth Reconciliation

## 1. Tax computation (what the portal does)

```
Taxable salary       = gross salary − min(gross/3, 5,00,000)
Financial assets     = Sanchayapatra gross profit + bank interest gross (− related fees)
Other heads          = rent, business, capital gains, other sources (if any)
Donation (Part-2)    = − listed donations (As-Sunnah etc.)
Net total income     = sum of the above
Gross tax            = slab tax on net total income
Rebate               = min(3% × net total income, 10% × allowable investment, cap)
Tax after rebate     = gross tax − rebate   (not below minimum tax)
Payments             = source tax (salary challans + Sanchayapatra TDS + bank TDS)
                       + AIT + refund adjustment + tax paid with return
Net payable          = tax after rebate − payments
```

Run `scripts/tax_calc.py input.json` to reproduce this before you fill the portal.
The portal's Tax & Payment page should match to the taka.

### Common sources of a small balance due

- Sanchayapatra profit taxed at the slab rate (e.g. 25%) while only 5–10% was withheld. This applies from tax year 2026-27, when the source tax stopped being final.
- Bank interest taxed at the slab rate while 10–15% was withheld.
- An employer that put a donation into the rebate base, which the return corrects. Usually this works in the taxpayer's favour.

### Common sources of a small refund adjustment

- Last year's excess payment that was never refunded. Claim it in Ledger → Adjustment of Tax Refund.

## 2. The asset/expense reconciliation (IT-10B / IT-10BB)

The portal's Assets & Liabilities summary checks:

```
Change in net wealth = Net wealth (30 Jun this year) − Net wealth (30 Jun last year)
Total fund outflow   = Change in net wealth + Annual living expense (incl. tax) + other outflows (gifts, losses)
Source of fund       = Income shown in return (after Part-2 donation) + exempt income + other receipts
Difference           = Source of fund − Total fund outflow          → must be 0
```

Important:
- "Income shown in the return" is **net of the Part-2 donation**, so do **not** list that donation again as an expense (philanthropy).
- "Annual living expense" is pulled automatically from the Expenditure page, **including** the tax line.
- Opening net wealth comes from last year's return (Import and Autofill brings it in).

### Building it

1. **Assets you can evidence**:
   - bank balances (statement closing)
   - spouse's balances (no TIN)
   - Sanchayapatra at cost
   - gold (qty + cost)
   - furniture and electronics: last year's figure, minus disposals at their value, plus purchases at cost
   - refundable deposits
   - money in transit
   - loans given that are still outstanding
2. **Liabilities**: card outstanding, loans.
3. **Expenses**: from the categorised outflows (see `06-eportal-walkthrough.md` for the line mapping). Add the unpaid card balance as spending if the opening card liability was 0.
4. **Other receipts**: insurance claims, cashback, refunds. Asset sale proceeds are not a receipt if the asset's value is reduced instead.
5. **Gifts**: Gift box (needs receiver TIN), or Other Special Expenses.
6. **Cash in hand** = balancing figure: `closing net wealth + liabilities − all non-cash assets`.

Run `scripts/wealth_reconcile.py` to get the cash figure and check that Difference = 0.

### The "balancing cash in hand" method: be honest about it

Preparers often make cash in hand the plug figure. If a previous return declared a large
cash balance that doesn't physically exist, carrying it forward keeps this year consistent
with the filed history. But tell the taxpayer the risk in one line: in an audit they could
be asked to show that cash. The taxpayer decides. Record the decision.

## 3. Rounding

The portal accepts whole taka only:
- Round each line to the nearest taka.
- Round TDS to the nearest taka.
- Round a donation **down**, so the claim never exceeds the receipt.
- Keep a note of the exact figures.
