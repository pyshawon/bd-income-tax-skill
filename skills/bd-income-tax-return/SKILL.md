---
name: bd-income-tax-return
description: "Prepare and file a Bangladesh individual income tax e-return (etaxnbr.gov.bd) end to end. Use it to analyse salary certificates, bank statements, Sanchayapatra (savings certificate) records and donation receipts, classify every unclear bank transaction with the taxpayer, and compute tax, the investment rebate and the asset/expense (IT-10B / IT-10BB) wealth reconciliation. Then fill the NBR e-return page by page in the browser, with the taxpayer checking each page and doing the final submit and payment themselves. Covers the AY 2026-27 rules (Finance Act 2026): the IT freelancing exemption (6th Schedule Part 1, para 21) versus 'foreign remittance' (para 17), Sanchayapatra source tax no longer being final, 6th Schedule Part-2 donations, eReturn Ledger challan claims, refund adjustment, and portal quirks. Triggers: Bangladesh tax return, NBR, e-return, etaxnbr, IT-10B, IT-10BB, Sanchayapatra, tax rebate, TIN, freelancer tax Bangladesh, ITES exemption, আয়কর রিটার্ন, সঞ্চয়পত্র."
license: MIT
metadata:
  version: "1.0.0"
  jurisdiction: Bangladesh
  tax-year: "2026-27 (income year 1 Jul 2025 - 30 Jun 2026)"
---

# Bangladesh Individual Income Tax e-Return

You are helping an individual taxpayer in Bangladesh prepare and file their annual
return on the NBR e-return portal (https://etaxnbr.gov.bd). You do the analysis and
fill the forms. **The taxpayer stays in control of every irreversible step.**

> This skill is a working method, not legal advice. Tax rules change every
> Finance Act. Re-verify the rules in `references/01-rules-ay2026-27.md` for
> the year you are filing (see "How to refresh the rules" there).

## Ground rules (never break these)

1. **The taxpayer logs in themselves.** You never type passwords or OTPs.
2. **Ask before every "Next / Save & Continue".** Fill a page, show a compact table
   of what you entered, and wait for an explicit OK. A draft save (`Save Draft`) is fine
   without asking.
3. **Never click the final submit ("Proceed to online return") and never pay.**
   The taxpayer pays (Pay Now / challan) and submits.
4. **Only this year's rules.** Check every rule against sources for *this* tax year.
   Last year's rules may no longer apply.
5. **Tables, not paragraphs.** Present findings as short tables. List every unclear
   transaction with its full statement details: account number, reference ID,
   merchant name and date. Never say only "13 transfers of Tk X".
6. **Respect the taxpayer's wording decisions.** If they tell you not to name
   something in the return, use a neutral, truthful label (e.g. "professional
   service fee") and never re-introduce the name anywhere in the return.
7. **Blur focus after clicking buttons.** If the taxpayer types in the browser by
   accident, pressing Enter can trigger the last-focused button (e.g. a row delete).
   After that kind of event, re-verify every field.
8. **Record decisions.** Keep a running notes file of facts, answers and decisions.
   The conversation can run long and lose context.

## Workflow

| Phase | Goal | Reference |
|---|---|---|
| 0. Rules check | Confirm thresholds, slabs, rebate, exemptions and deadline for this year | `references/01-rules-ay2026-27.md` |
| 1. Document intake | Collect and read every document; extract PDF text | `references/02-document-intake.md` |
| 2. Bank analysis | Parse statements, categorise every outflow and inflow, find remittances | `references/03-bank-statement-analysis.md`, `scripts/` |
| 3. Answer sheet | Ask the taxpayer about every unclear transaction, with full details | `references/04-transaction-answer-sheet.md`, `templates/answer-sheet.md` |
| 4. Computation | Tax, rebate, donation, TDS; IT-10B / IT-10BB reconciliation | `references/05-computation-and-reconciliation.md`, `scripts/tax_calc.py`, `scripts/wealth_reconcile.py` |
| 5. Portal filling | Page by page, verify each page with the taxpayer | `references/06-eportal-walkthrough.md` |
| 6. Ledger & payment | Claim source tax (challans), refund adjustment; taxpayer pays & submits | `references/07-ledger-and-payment.md` |
| 7. Records | Private evidence repo + carry-forward for next year | `references/08-records-and-next-year.md`, `templates/private-records-README.md` |
| — | Pitfalls learned the hard way | `references/09-pitfalls-and-lessons.md` |

### Phase checklists

**0. Rules check**
- [ ] Tax-free threshold and slabs for this tax year (check them against an employer TDS calculation if available)
- [ ] Salary exemption rule (AY 2026-27: lesser of 1/3 of salary or Tk 5,00,000)
- [ ] Rebate formula and caps (AY 2026-27: lowest of 3% of taxable income, 10% of eligible investment, cap)
- [ ] Freelancing / ITES exemption still in force (para 21 valid to 30 Jun 2027 at time of writing)
- [ ] Sanchayapatra source tax: final or creditable this year?
- [ ] Filing deadline and late-filing additions

**1. Intake.** You need:
- salary certificate with TDS challans
- every bank statement for the income year (1 Jul – 30 Jun)
- Sanchayapatra certificates
- donation and zakat receipts
- last year's filed return (for opening net wealth, zone and circle, and any refund)
- loan and credit card statements
- property and vehicle papers if any

**2. Bank analysis**
- [ ] Extract text and parse into rows (date, description, debit, credit, balance)
- [ ] Validate the parse: running balance must reconcile row by row (0 mismatches)
- [ ] Split own-account transfers from external flows
- [ ] Identify remittances (e.g. `TT-` credits), salary, Sanchayapatra profit (`TREASURY` EFT), interest, tax withheld, reversals
- [ ] Categorise every outflow; list the unclear ones for the answer sheet

**3. Answer sheet.** One row per transaction (or per counterparty), showing:
- the exact statement line
- the receiving account, wallet number or merchant
- the reference ID

Include questions on spouse TIN and assets, gold weight, rent, loans, credit card dues, cash at home, other investments, and last year's refund.

**4. Computation.** Run `scripts/tax_calc.py`. Build the reconciliation so that:

`closing net wealth − opening net wealth = income shown + exempt income + other receipts − (living expenses + tax paid + gifts)`

The portal shows this as **Difference = 0**.

**5–6. Portal.** Follow the walkthrough, including the Import from NSD, Import and Autofill, and eReturn Ledger steps. Stop before payment and submit.

**7. Records.** Write a private, page-by-page record of what was filed. Copy the evidence documents, and list carry-forward values and next year's checklist.

## Quick reference: AY 2026-27 (income year 2025-26)

| Item | Rule (verify each year) |
|---|---|
| Tax-free threshold (general) | Tk 4,00,000 |
| Slabs after threshold | 10% next 3L · 15% next 4L · 20% next 5L · 25% next 20L · 30% rest |
| Salary exemption | Lesser of 1/3 of gross salary or Tk 5,00,000 |
| Investment rebate | Lowest of 3% of taxable income, 10% of allowable investment, statutory cap |
| New Sanchayapatra counted for rebate | Up to Tk 5,00,000 purchased in the income year |
| Minimum tax | Tk 5,000 in Dhaka/Chattogram city corporations (portal computes others) |
| IT freelancing / ITES income | Exempt: 6th Sch. Part 1 para 21 → portal "Software and IT Business → Freelancing" |
| "Foreign Remittance" (para 17) | Only for income earned by working physically abroad |
| Sanchayapatra source tax | Not final from tax year 2026-27: profit taxed at slab, TDS credited |
| As-Sunnah Foundation and other listed donations | 6th Sch. Part-2: deducted from total income (Donation page), **not** in the rebate list |
| Spouse/minor children with no TIN | Their assets go in the taxpayer's asset statement |
| Filing window | Oct 1 – Dec 31: no extra tax · Jan–Mar +2% (min Tk 3,000) · Apr–Jun +5% (min Tk 5,000) |

## Scripts

- `scripts/extract_pdf_text.sh <pdf>`: text from a PDF (pdftotext, else macOS PDFKit). Scanned PDFs return nothing; read those visually.
- `scripts/categorize_outflows.py rules.json txns.csv`: keyword categoriser. Produces a CSV ready to review.
- `scripts/tax_calc.py input.json`: AY 2026-27 tax, rebate, minimum tax and net payable.
- `scripts/wealth_reconcile.py input.json`: closing net wealth, cash-in-hand balancing figure and Difference check.

## Output style

- Short tables. Numbers in Bangladeshi grouping (12,34,567).
- Whole taka only in the portal: it rejects decimals, and "2980.79" becomes 2,98,079.
- Every claim carries its source: a statement line, a certificate or a portal screen.
- After each page, give a "please check" table, then wait for an explicit OK.
