# Bangladesh Income Tax e-Return: a Claude Skill

A [Claude Code](https://claude.com/claude-code) skill that helps an individual taxpayer in
Bangladesh prepare and file their annual income tax return on the NBR e-return portal
(**etaxnbr.gov.bd**). It covers everything from the first bank statement to a balanced
asset statement, with the taxpayer checking every page.

**Current rules: tax year 2026-27** (income year 1 July 2025 – 30 June 2026),
Income Tax Act 2023 as amended by the Finance Act 2026.

> ⚠️ This is a working method and checklist, not legal or tax advice. Rules change
> every Finance Act. Verify them for the year you file, and use a qualified tax
> practitioner for anything unusual.

---

## What it does

| Step | What Claude does | You do |
|---|---|---|
| 1. Rules check | Confirms this year's threshold, slabs, rebate, exemptions and deadline, using this year's sources only | — |
| 2. Document intake | Reads the salary certificate, bank statements, Sanchayapatra, donation receipts and last year's return | Provide the PDFs |
| 3. Bank analysis | Parses every transaction (balance-validated), separates own transfers, finds remittances, profit, interest and tax withheld, and categorises spending | — |
| 4. Answer sheet | Lists every unclear transaction **with its full statement details** (account number, RRN, merchant, wallet number) | Answer each line |
| 5. Computation | Tax, rebate, Part-2 donation, TDS; asset/expense reconciliation to **Difference = 0** | Approve decisions |
| 6. Portal filling | Fills each e-return page and shows a "please check" table | OK each page |
| 7. Ledger | Claims salary challans and last year's refund in the eReturn Ledger | — |
| 8. Pay & submit | **Never** pays or submits | **You** pay and submit |
| 9. Records | Builds a private evidence repo and next year's carry-forward | Keep it private |

## What's new for tax year 2026-27

- **Filing deadline:** the fixed 30 November "Tax Day" is gone. Filing from 1 Oct to 31 Dec adds no extra tax. January–March adds +2% (min Tk 3,000). April–June adds +5% (min Tk 5,000).
- **Sanchayapatra source tax is no longer final.** Profit is taxed at your slab rate and the 5% or 10% withheld is credited. Expect a small balance due even when salary TDS is exact.
- **Freelancers:** IT freelancing income is exempt under **6th Schedule Part 1, para 21** (valid to 30 June 2027). In the portal: *Tax Exempted Income → Software and IT Business → Freelancing*. **"Foreign Remittance" (para 17) is for income earned while working abroad.** Salary from remote employment is not freelancing.
- **6th Schedule Part-2 donations** (As-Sunnah Foundation, the PMEAT fund, girls' schools and colleges, technical institutes, national R&D institutes) are **deducted from income** on the Donation page. They are not part of the 10% investment rebate.
- Threshold **Tk 4,00,000**; slabs 10/15/20/25/30%. Salary exemption is the lesser of 1/3 or Tk 5 lakh. Rebate is the lowest of 3% of taxable income, 10% of investment, or the cap.
- **Portal quirks:**
  - Amount fields take whole taka only; decimals are silently mangled.
  - Gift rows need the receiver's TIN.
  - Imported last-year rows can block saving.
  - Salary TDS only counts once it is claimed in the eReturn Ledger.

Full details and sources: [`skills/bd-income-tax-return/references/01-rules-ay2026-27.md`](skills/bd-income-tax-return/references/01-rules-ay2026-27.md).

## Install

**As a Claude Code plugin** (recommended):

```text
/plugin marketplace add pyshawon/bd-income-tax-skill
/plugin install bd-income-tax@bd-income-tax
```

**Or copy the skill folder:**

```bash
git clone https://github.com/pyshawon/bd-income-tax-skill.git
cp -r bd-income-tax-skill/skills/bd-income-tax-return ~/.claude/skills/
```

Then ask Claude something like *"Help me file my Bangladesh tax return for 2026-27"*,
or invoke the skill by name.

The browser-filling steps work best with **Claude in Chrome**, so Claude can operate the
portal in your logged-in session. You always log in yourself.

## Repository layout

```
skills/bd-income-tax-return/
├── SKILL.md                          # ground rules, workflow, quick reference
├── references/
│   ├── 01-rules-ay2026-27.md         # this year's rules + how to refresh them
│   ├── 02-document-intake.md
│   ├── 03-bank-statement-analysis.md # parsing & BD bank narration patterns
│   ├── 04-transaction-answer-sheet.md
│   ├── 05-computation-and-reconciliation.md
│   ├── 06-eportal-walkthrough.md     # every page and field of the e-return
│   ├── 07-ledger-and-payment.md      # challan claims, refund adjustment, payment
│   ├── 08-records-and-next-year.md
│   └── 09-pitfalls-and-lessons.md
├── scripts/
│   ├── extract_pdf_text.sh / pdftext.js
│   ├── categorize_outflows.py
│   ├── tax_calc.py                   # reproduces the portal's Tax & Payment page
│   └── wealth_reconcile.py           # reproduces the A&L summary; cash-in-hand plug
├── templates/
│   ├── answer-sheet.md
│   └── private-records-README.md
└── examples/                         # sample inputs (fictional numbers)
tests/test_scripts.py
```

## Scripts

```bash
python3 skills/bd-income-tax-return/scripts/tax_calc.py skills/bd-income-tax-return/examples/tax_input.example.json
python3 skills/bd-income-tax-return/scripts/wealth_reconcile.py skills/bd-income-tax-return/examples/wealth_input.example.json
python3 -m unittest discover -s tests -v
```

Both calculators were checked against real portal results for tax year 2026-27. They
matched to the taka.

## Safety and privacy

- Claude never enters passwords, OTPs or payment details, and never clicks the final submit or pay.
- Each page needs your OK before Claude moves on.
- **Keep your personal data out of this repository.** The `.gitignore` blocks PDFs and CSVs. Store your documents in a separate **private** repository (template included).

## Contributing

Rules change every year. PRs are welcome for:
- new Finance Act changes, with sources
- portal changes (field names, new steps)
- statement formats from more banks
- tests

Please never include real taxpayer data in issues or PRs.

## License

MIT. See [LICENSE](LICENSE).
