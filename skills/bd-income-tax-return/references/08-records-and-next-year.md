# Phase 7: Records and Next-Year Carry-Forward

Keep two things separate:

| Repository | Visibility | Contents |
|---|---|---|
| This skill | Public | Method, rules, scripts, templates. **No personal data.** |
| Taxpayer's records | **Private** | Source documents, filed figures, answers, decisions, evidence index, next-year checklist |

## Private records layout (template: `templates/private-records-README.md`)

```
<records-repo>/
├── README.md                    # years filed, status, how to use with the skill
├── NEXT-YEAR.md                 # carry-forward values + document checklist
└── AY2026-27/
    ├── README.md                # summary numbers, status (paid? submitted?)
    ├── 01-filed-entries.md      # page-by-page, exactly as typed into the portal
    ├── 02-computation.md        # tax, rebate, TDS, net payable
    ├── 03-assets-liabilities.md # each asset with basis (cost, estimate method)
    ├── 04-expenditure.md        # each line with breakdown and source
    ├── 05-transactions.md       # answer sheet results with statement identifiers
    ├── 06-remittance-evidence.md# income-type evidence index (e.g. TT refs)
    ├── 07-tax-deducted.md       # challans, NSD TDS, bank TDS, refund adjustment
    ├── 08-decisions.md          # choices made and why (exemption basis, cash method…)
    ├── 09-open-items.md         # payment, follow-ups
    ├── source-documents/        # PDFs, CSVs (copies)
    └── filed/                   # acknowledgement, final return PDF, payment receipt
```

## Evidence index: what NBR may ask for

| Claim | Evidence |
|---|---|
| Salary and TDS | Salary certificate; challans |
| Freelancing exemption | Bank statement credits (TT refs), contracts or invoices, platform reports; PRC/encashment certificates from the bank on request |
| Sanchayapatra | Certificates; NSD source-tax certificate |
| Donation | Receipt with SRO number; bank or card debit |
| Assets bought | Invoices / card bills / transfer lines |
| Gold (estimated weight) | Purchase debit + BAJUS rate on date + method note |
| Liabilities | Card statement at 30 June |
| Spouse's balance | Spouse's bank statement at 30 June |

## NEXT-YEAR.md must contain

- Closing net wealth and every asset value (next year's opening figures)
- Investments maturing, and next profit dates and TDS rates
- Deposits that may turn into expenses (e.g. a forfeited rent advance)
- Liabilities to track (card balance)
- Family TIN changes (e.g. spouse getting a TIN moves their assets off your statement)
- Rule items to re-verify (exemption expiry dates, Sanchayapatra rule, deadline)
- Document checklist with dates
- Lessons from this year (portal quirks, what took longest)
