# Phase 2: Bank Statement Analysis

Goal: every taka that moved in the income year is assigned to exactly one place:
- income
- exempt income
- other receipt
- own transfer
- asset bought or sold
- liability
- living expense
- gift
- tax

## 1. Parse into rows

Target columns: `bank, date, description, debit, credit, balance`.

Statement layouts differ:
- **Single-line layouts** (e.g. many City Bank statements): one regex per line works: `date  description  [chq]  withdrawal  deposit  balance`.
- **Multi-line layouts** (e.g. EBL): the narration wraps across lines, and amounts can sit at page ends, sometimes *before* their date line. Assign amount lines to pending transactions in order (FIFO). Keep an "orphan" queue for amounts that appear before their date.
- Strip page-footer text that gets glued into narrations ("This document is verifiable…").

**Validate:** for each row, `prev_balance − debit + credit = balance`. Keep fixing the parser until there are 0 mismatches. A parser that silently drops rows will corrupt everything downstream.

## 2. Recognise transaction types (Bangladesh banks)

| Pattern (examples) | Meaning |
|---|---|
| `TT-#########` credit | Inward foreign remittance (telegraphic transfer) |
| `EFT ... TREASURY SINGLE ...` credit | Sanchayapatra profit (net of source tax) |
| `SP Issuance 3MS <reg>` debit | Sanchayapatra purchase |
| `Int.Pd` / `IC INTEREST LIQUIDATION` | Bank interest |
| `WTax` / `WITHOLDING SOURCE TAX` | Tax deducted on interest |
| `EXCISE DUTY` | Govt excise on balances (a charge, not tax credit) |
| `CT/FT-CBLTA-<ref>-<acct>` | Transfer to another account in the same bank (full receiving account number) |
| `CITYTOUCH/NPSB-<acct>` / `CT-NPSB-<BANK>-<ref>-<acct>` | Interbank transfer (NPSB); receiving account shown |
| `NPSB FUND TRANSFER <card>‖<RRN>‖DC TO NPSB ACCOUNT` | Debit-card-to-account transfer. **Receiver not printed**: ask the taxpayer to check the app history by RRN |
| `NPSB IN/<BANK>/<acct>` | Interbank transfer received, from the account shown |
| `...MFS Transfer-bKash ... 01XXXXXXXXX` | bKash transfer; receiving wallet number printed (EBL Skybanking) |
| `CITYTOUCH-BKASH-<ref>` | bKash transfer; only a reference is printed |
| `ATM WDL<location>` / `EBL ATM Cash Withdrawal ... <location>` | ATM cash; location printed |
| `CASH WITHDRAWAL BY <name>` | Counter cash withdrawal |
| `PURCHASE CARD <merchant>>` / `VISA POS TXN ... <merchant>` | Card purchase |
| `... Credit Card ... Payment` / `CITY TOUCH/CARD PAYMENT` | Credit card bill payment |
| `REVERSED : ...` / ATM reversal with the same RRN | Reversal. Net it off against the original |
| `EFT INFLOW - <BANK>, <payer code>` | Incoming EFT (e.g. insurance claim, refund) |
| `CashBack` | Card cashback (other receipt) |

## 3. Own transfers

Match outflows from account A with inflows to account B: same amount, within 0–2 days.
Exclude matched pairs from income and expense.

An outflow on 30 June with no matching inflow by 30 June is **money in transit**. It
is still the taxpayer's asset at year end. Record it under "Other Deposits, Balance
and Advance".

## 4. Categorise

Use `scripts/categorize_outflows.py` with a rules file (keyword → category), then review by hand. Typical categories:
- food_grocery_dining
- clothing_household_shopping
- baby_kids
- medical
- utilities_phone
- transport
- travel
- electronics
- jewellery
- mobile_money
- cash_withdrawal
- transfer_other_bank
- credit_card_bill
- bank_fees_tax
- donation
- sanchayapatra
- own_transfer

## 5. Produce the "unclear" list for the answer sheet

Include, with **full identifiers** (account number, reference/RRN, merchant, wallet number, ATM location):
- all transfers to other people's accounts (group by receiving account)
- debit-card NPSB transfers (receiver not printed; give the RRN)
- bKash/Nagad, grouped by receiving number; City-style refs listed individually
- counter cash withdrawals
- ATM cash, grouped by location, with count, period and total
- large card bills (what was bought)
- jewellery, electronics and furniture merchants (asset or expense?)
- unexplained inflows (sale of assets, loan repayments, insurance claims)

## 6. Totals to carry forward

- External inflows by type: remittance, net salary, Sanchayapatra net profit, interest, insurance, asset sales, cashback, refunds
- External outflows by category
- Closing balances per account at 30 June
- Remittance evidence index (date, TT reference, BDT amount, total)
