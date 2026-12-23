# Phase 6: eReturn Ledger, Payment and Submission

Open it from Tax & Payment → **Update Tax Payment Status**. This opens
`ledger.etaxnbr.gov.bd`; in browser automation, re-check permissions for this domain.

## Ledger menu

- **Claim Source Tax**:
  - Salary (iBAS++)
  - **Salary (Others)** (private employers, section 86)
  - Bank/FI Interest/Profit
  - Dividend
  - Service Payment
  - Sanchayapatra
  - Import
  - Commercial Vehicle
  - Others
- Claim AIT
- Tax Paid with Return (73)
- Environmental Surcharge
- **Adjustment of Tax Refund**
- Adjustment of carry-forward tax u/s 163
- **Tax Payment Status** (summary)

Bank interest and Sanchayapatra TDS entered on the Income pages usually appear
automatically. Salary TDS needs claims.

## Salary (Others): one row per challan

| Field | Entry |
|---|---|
| Depositing Authority | Employer name |
| Payment Document Type | Challan (or Certificate) |
| Challan/Certificate Reference No. | e.g. `2526-00xxxxxxx` exactly as on the salary certificate |
| Challan/Certificate Date | Type `dd-mm-yyyy` (the date picker also works) |
| Challan/Certificate Amount | Whole taka |
| Claimed Amount | Same |

- Click the green **Save** on the row, then **Add** for the next row.
- The June salary challan dated in July of the next year is still part of this year's TDS. It was accepted.
- Check that "Total Claimed Amount" equals the certificate's TDS.
- The later Return View showed bank and branch filled in for each challan, which suggests the treasury verified them.

## Adjustment of Tax Refund

The fields all come from last year's return:
- Assessment Year
- **Return Register No.** ("Serial No. of Return Register")
- Date of Submission
- Return Filing **Zone**, then **Circle** (the circle list loads after the zone)
- Refund Amount
- Adjustment Claim Amount

NBR checks this against its records. If they disagree, they may later ask for the amount back.

## Tax Payment Status

The summary shows:
- source tax
- AIT
- tax paid with return
- environmental surcharge
- refund adjustment
- carry-forward
- total

**Done? Go to eReturn** returns you to Tax & Payment with Net Payable updated.

## Payment (taxpayer only)

- **Pay Now** offers "Challan" and "Sonali Bank". Both route through the **Sonali payment gateway**.
- Error "Payment through Sonali Gateway is not available right now": the gateway is down (common in the December rush, evenings and weekends). Options:
  1. Retry during bank hours (Sun–Thu, about 10:00–16:00).
  2. Pay an e-challan separately (Automated Challan System, or a Sonali Bank branch). Then record the challan in Ledger → **Tax Paid with Return (73)**. Net Payable becomes 0.
- Ledger → **Tax Paid with Return (173)** asks only for the challan number. It fetches the rest and **accepts only section-173 challans**. A challan issued under s.86 is rejected with "Invalid section: 86" (see pitfall 21).
- **Never click "Proceed to online return" while Net Payable > 0** unless the taxpayer explicitly decides to.

## Submission (taxpayer only)

1. The taxpayer opens **Return View** and reviews everything.
2. Payment is reflected and Net Payable = 0.
3. The taxpayer clicks **Proceed to online return** and completes the submission steps.
4. Download the **acknowledgement** and the **final return PDF** (Tax Record → Acknowledgement / Return). Store them in the private records repo.
