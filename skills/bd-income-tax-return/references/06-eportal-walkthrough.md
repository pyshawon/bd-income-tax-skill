# Phase 5: NBR e-Return Portal Walkthrough (etaxnbr.gov.bd)

Steps across the top:

**Assessment → Income → Rebate → Donation (6th Schedule) → Expenditure → Assets &
Liabilities → Tax & Payment → Return View**

Path: Submission → Regular e-Return.

General behaviour:
- **Save Draft** saves without moving. **Save & Continue** saves and moves on. Ask the taxpayer before Save & Continue.
- Step buttons at the top let you jump between pages. Save first, or you'll get an "unsaved changes" prompt; choose "Continue Without Saving" only if you changed nothing.
- **No decimals** in amount fields. Typing "2980.79" gives 2,98,079. Use whole taka.
- Many selects need a **green ✓ button** after choosing a type (financial asset type, exempt income type).
- Tables add **one row at a time**: "Please complete current row(s) before adding a new one".
- `form_input` works on native `<select>`. Custom dropdowns (ng-select) need a click on the option. Typing into inputs works better than programmatic value setting.
- Toast messages appear briefly at the top right. Read them immediately.
- After clicking a button, **blur focus**: `document.activeElement.blur()`.

## Page 1: Assessment (`regular-return`)

| Field | Entry |
|---|---|
| Return scheme | Self (prefilled) |
| Assessment year | Prefilled |
| Income year | 01-07-YYYY to 30-06-YYYY |
| Resident status | Resident |
| Any income fully exempted from tax? | **Yes** if freelancing/ITES income (and for other exempt income) |
| Heads of income | Tick only what applies: Employment; Financial Assets (Sanchayapatra/interest); Rent; Business; Capital Gains; Other Sources |
| Income earned outside Bangladesh | Leave **unticked** for a resident freelancer (the exemption covers it) |
| Income of spouse/minor children | Only if they have income not assessed separately |

## Page 2: Additional Information

| Field | Entry |
|---|---|
| Location of main source of income | Dhaka North / **Dhaka South** / Chattogram / Other City Corp / Other area (sets minimum tax) |
| Special benefit boxes | Only if applicable |
| Claim tax rebate for investment? | Yes if any rebate investment. It may be pre-selected Yes; switching to No shows "This Action will Remove All Your Rebate Data". Harmless on a new return |
| Donation under 6th Schedule Part-2? | **Yes** for As-Sunnah or another listed institution |
| IT-10B: Gross wealth over **Tk 50,00,000** / motor car / offshore property / shareholder director / house property | Answer truthfully. "Gross wealth over 50 lakh" may be pre-selected Yes |
| "IT10B may not be mandatory. Still want to submit?" | Appears when all are No. Yes = file the asset statement voluntarily (see rules §9) |

## Income → Income from Employment

1. Employment Type: Private/Other than Government Pay Scale (or the government options).
2. Name of employer, designation, shareholder-director box.
3. Particulars: Basic, House Rent Allowance, Medical, Conveyance, Festival Bonus. Use **Add More** for the rest (e.g. "Other, If Any (Give Detail)" → description + amount).
4. Non-cash benefits if any.
5. Check **Employment Summary**: total, exempt (1/3 or 5 lakh), taxable. It must match the employer's figure.

## Income → Income from Financial Assets

- **Interest From Sanchayapatra** → ✓ → **Import From NSD** → tick only certificates **with profit this year** → Import. The registration number, issue date, value, gross interest and TDS fill in automatically.
- **Add Another Type** → **Interest/Profit (Bank/FI)** → ✓ → one row per account:
  - bank (select) and account type (Savings/SND/Others)
  - branch and account number
  - gross interest
  - related fees: **required**, type 0
  - TDS
  - **year-end balance**
- Net income and total TDS show below. Check them.

## Income → Tax Exempted Income

- Type list: Foreign Remittance · **Software and IT Business** · Exempted bonds · Welfare allowance · Govt rewards · Old home · Prize · Pension · Universal Pension · Other 6th Sch. Part 1 · Exemption by SRO.
- For a resident IT freelancer: Software and IT Business → ✓ → Type of Business **Freelancing**.
  - Other types are available: Software Development, SaaS, Website Development, AI solutions, and so on.
  - Business name and address.
  - Maintain books = **No**.
  - Receipts = Gross Profit = total; Expenses = 0 (required).

## Rebate

- Tick **Approved Sanchayapatra & Other Govt. Securities** → **Import From NSD** → tick certificates **purchased in the income year** → Import.
- Totals show "Total Actual Investment" and "Total Allowable Investment for Rebate".
- Do **not** put private foundations under "Zakat Fund (under Zakat Fund Management Act 2023)".

## Donation (6th Schedule)

One row per donation:
- category (e.g. **As-Sunnah Foundation**)
- name (auto)
- donor bank and account
- receipt number
- receipt date (date picker; use the payment date)
- receiver bank and account
- amount

The Tax & Payment page then shows "Donation (6th Schedule): −amount", subtracted from income.

## Expenditure

If IT-10B is not mandatory, the page first asks "IT10BB is not mandatory for you. Still want to submit?". Answer Yes if you are filing IT-10B, since the living expense feeds its reconciliation.

Expandable lines (click the ⊕ icon to open sub-lines):

| Line | Sub-lines |
|---|---|
| Expenses for food, clothing and other essentials | — |
| Accommodation expense | — (rent incl. service charge, house shifting) |
| Auto and transportation | Driver's salary, fuel and maintenance · Other transportation |
| Household and utility | Electricity · Gas, water, sewer and garbage · Phone, internet, TV and subscription · Home-support stuff and other |
| Education | — |
| Festival and other special | Festival, party, events · Domestic and overseas tour · Philanthropy · **Other special expenses** (gifts without receiver TIN) |
| Any other expenses | — (medical, money to family, card spending, fees…) |
| Tax, charges, etc. paid in the year | Payment of tax at source & advance tax · Payment of tax, surcharge or other amounts |
| Interest on personal loan / Environmental surcharge | — |

- Every amount has a **comment** field. Write a short breakdown (e.g. "Rent incl. service: 30,000 × 5 (Jul–Nov), 45,000 × 7 (Dec–Jun); house shifting 20,000").
- Do not include the Part-2 donation (already deducted from income).
- Do not include assets bought (they go on the Assets page).

## Assets & Liabilities

- **Import and Autofill** (last year's A&L) brings in the previous assets and net wealth.
  - **Legacy imported rows can be read-only and missing dates.** Example: a Sanchayapatra row with no issue date blocks saving with "Please fill all the required fields".
  - Fix: delete the legacy row and **Import From NSD** again, which brings in dates.
  - Guard `window.confirm` before clicking delete so a native dialog can't freeze the automation.
- Sections:
  - Business Capital
  - Non-Agricultural / Agricultural Property
  - Financial Assets (Shares, **Sanchayapatra** [Import From NSD], FDR, DPS, **Loans Given**, PF, Other)
  - Motor Car
  - **Gold, Diamond, Gems** (particulars, acquisition: Purchase/Inheritance/Gift, quantity, unit Bhori/Tola/Gram/Kg, value)
  - **Furniture, Equipment and Electronics** (particulars, acquisition, quantity, value)
  - Other Assets of Significant Value
  - **Cash and Fund Outside Business**:
    - Banks/Cards/E-cash: type, bank, account, balance. "Import from Income" pulls the interest-page accounts.
    - **Cash in Hand**
    - **Other Deposits, Balance and Advance** (rent deposit, money in transit)
  - Asset Outside Bangladesh
- Liabilities: **Borrowing from Bank/FI** (bank, institute name auto, account number, purpose, balance) · Unsecured Loan · Other Loan or Overdraft.
  - The account-number and purpose inputs can be swapped if you type by element reference. Verify by reading the values back.
- Other Outflow:
  - Annual living expense (auto, includes tax)
  - Loss/other expense
  - **Gift, Donation and Contribution** (particulars, receiver and description, **receiver TIN required**, amount)
- Sources of Fund:
  - income shown (auto, net of Part-2 donation)
  - exempt income (auto)
  - **Other Receipts** (particulars, reference, amount: e.g. gift received from a spouse or parent with the donor's TIN in the reference, insurance claim, cashback)
- Net wealth of previous income year (auto from import; check it against last year's return). For a **first-time filer** the field is editable: enter the 30 June balances of the previous year (from the statement opening balances).
- **Summary → Difference must be 0.** Set cash in hand last, so that it does.

## Tax & Payment

- Shows total income, tax computation, rebate, minimum tax, source tax breakdown (Salary iBAS++/Others, Bank, Saving Certificate…), AIT, tax paid with return, refund adjustment, and **Net Payable**.
- Source tax from the financial-assets page appears automatically. Salary TDS appears only after it is claimed in the **eReturn Ledger** (see `07-ledger-and-payment.md`).
- When TDS exceeds the tax (e.g. a zero-tax return with bank-interest TDS), the page shows **Refundable**. Claim it next year via Ledger → Adjustment of Tax Refund.
- Buttons:
  - **Update Tax Payment Status** (opens the Ledger)
  - Save / Reset Calculation
  - **Pay Now** (taxpayer only)
  - **Proceed to online return** (taxpayer only, after Net Payable = 0)

## Return View

A full IT-11GA preview. "Serial No. of Return Register" is blank until submission, which
is a useful check that nothing has been submitted yet.

- The bottom of the page has a **Submit Return** button: **taxpayer only**.
- The printed IT-10BB groups lines differently from the entry page (home-support under Utility; "any other" under Festival & Special). The totals are unchanged.
- TIN and date of birth render as digit boxes, so text extraction shows them blank. Check with a screenshot.
