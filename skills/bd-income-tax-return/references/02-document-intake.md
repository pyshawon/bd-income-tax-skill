# Phase 1: Document Intake

## Checklist to request from the taxpayer

| Document | Why | Notes |
|---|---|---|
| Salary certificate (employer letterhead) | Salary heads, TDS total, **challan list** (number, date, bank, branch, amount) | Often a scanned image. Read it visually |
| Bank statements, **all accounts**, 1 Jul – 30 Jun | Income, expenses, assets, remittances, interest and TDS | Ask for unlocked PDFs |
| Sanchayapatra purchase certificates | Rebate (new purchases), asset values | "Import from NSD" will confirm |
| Donation / zakat receipts | Donation deduction or rebate | Check which SRO the receipt cites |
| Last year's filed return (PDF) | Opening net wealth, assets, register number, zone/circle, refund | The e-return can also import last year's assets |
| Credit card statement as of 30 June | Liability | Exact outstanding figure |
| Loan statements | Liability, interest | |
| Property / vehicle papers | Assets | Cost value |
| Spouse/children info | TIN status; balances if no TIN | Exact balance at 30 June |
| Freelance evidence | Contracts, invoices, platform reports | Keep for audit; not uploaded |
| PRC / encashment certificates | Remittance proof | Optional. Banks issue them in 1–3 working days if NBR asks |

## Extracting text

```bash
scripts/extract_pdf_text.sh statement.pdf > statement.txt
```

- Uses `pdftotext -layout` if installed, else the macOS PDFKit JXA script (`scripts/pdftext.js`).
- **Image-only PDFs** (scanned certificates) return 0 characters. Open them with an image-capable reader and transcribe.
- Keep scratch files in a temporary folder. Copies of the originals go in the private records repo at the end.

## What to pull out of each document

**Salary certificate**
- Gross by head
- Total
- TDS total
- Every challan: number, date, bank, branch, amount

Sum the challans; the total must equal the certificate's TDS.

Then check the employer's TDS against the rules: tax on (gross − exemption) − rebate on declared investments = TDS.
- If it matches exactly, you have also confirmed the year's slabs.
- If it doesn't, find out why: a missed investment, a bonus, a different threshold.

**Last year's return**
- Net wealth at 30 June (the opening figure)
- Asset list
- Cash in hand (often a balancing figure)
- Exempt income lines and their labels
- Excess payment (refund) claimed
- Serial No. of Return Register, submission date, Circle, Taxes Zone

**Sanchayapatra certificate**
- Registration number, scheme, issue date, amount, profit rate and frequency
- Source tax rate on profit

**Donation receipt**
- Organisation, registration number, SRO number, receipt number, amount, period
- Receiver bank and account
- Find the payment in the bank statement and use that date as the receipt date

## Sanity checks before analysis

- Statement opening balance = previous year's closing balance.
- Salary credits in the statement: often the June salary is paid in July. Note which months fall inside the income year.
- The number of remittance credits matches the taxpayer's expectation. If a month is missing, ask (e.g. "February's arrived in April").
