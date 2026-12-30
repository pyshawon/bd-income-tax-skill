# Pitfalls and Lessons

| # | Pitfall | Fix |
|---|---|---|
| 1 | Parser silently dropped about 20% of rows on a multi-line statement | Validate the running balance row by row; FIFO-assign amounts and keep an orphan queue |
| 2 | Telling the taxpayer "13 transfers totalling X" | They couldn't recognise them. List the account number, RRN, merchant and wallet number per row |
| 3 | Mistyped account digits in a summary (e.g. "ending 1234" vs the real "…4321") | Copy identifiers straight from the parsed data, never retype them |
| 4 | Decimal amounts in portal fields | The portal strips the dot, so 2980.79 became 2,98,079. Use whole taka, and read values back |
| 5 | Choosing "Foreign Remittance" for a resident freelancer | Use Software and IT Business → Freelancing (para 21) |
| 6 | Putting a listed donation into the rebate, or into both rebate and donation | Part-2 donations go only on the Donation page (a deduction) |
| 7 | Counting the Part-2 donation again as a philanthropy expense | Income shown is already net of it |
| 8 | Gift rows rejected for a missing receiver TIN | Move gifts to Expenditure → Other Special Expenses with a description |
| 9 | Imported last-year Sanchayapatra row without an issue date blocked saving | Delete it and Import From NSD again |
| 10 | Typing by element reference put text into the neighbouring input | Read row values back after typing; fix by coordinates if needed |
| 11 | Taxpayer typed "OK" + Enter into the browser by accident, which deleted a row and overwrote a description | Blur focus after clicks. After any surprise, diff every field against your notes |
| 12 | Native `confirm()` dialogs can freeze browser automation | Temporarily stub `window.confirm = () => true` before deletes, then restore it |
| 13 | Money that left account A on 30 June but reached account B on 1 July | Record it as "money in transit" under Other Deposits |
| 14 | June salary paid in July | Income-year salary still comes from the certificate; the statement timing doesn't matter |
| 15 | Spouse balance "4–5 lakh, not sure" | Ask for the exact figure from the app. Never estimate a bank balance |
| 16 | Taxpayer asked for a business or entity not to be named in the return | Use a neutral, truthful label; never re-introduce the name |
| 17 | Sonali gateway "not available right now" | Retry in bank hours, or pay an e-challan and record it under Tax Paid with Return |
| 18 | Long session lost context | Keep a running notes file of facts, answers and decisions |
| 19 | Over-asking | Batch questions in one table; give a sensible default ("unless you say otherwise I'll assume…") |
| 20 | Reading old-year rules | Verify every rule against this tax year's sources |
| 21 | Balance-tax challan generated under **section 86** (salary) instead of **173** (tax paid with return). Ledger → Tax Paid with Return rejects it: "Invalid section: 86" | When paying through the A-challan system, a bank or MFS, choose *tax paid with return / s.173*. If it already happened, the taxpayer can claim the challan under Claim Source Tax → Salary (Others), s.86, depositor "Self". This brings Net Payable to 0, but salary TDS then exceeds the employer certificate, so keep the challan PDF. The alternatives are paying again under s.173 and adjusting the first payment later, or asking the circle for a correction |
| 22 | Bank app statements (e.g. DBBL NexusPay) cap the range at about 6 months, paginate, and the pasted ranges overlap | Ask for ranges that together cover 1 July to 1 July. Dedupe, then check each range's opening + deposits − withdrawals = closing against the app's own totals |
| 23 | A spouse balance quoted "from memory" turned out to be the balance on a different date (after a December remittance), not 30 June | Take the 30 June balance from the statement or the bank's tax certificate (which states "Balance as of 30-06") |
| 24 | Taxpayer said the spouse "has no income; all money is from me", but the spouse's statement showed foreign remittances and Payoneer BEFTN credits | Classify every deposit. Odd amounts and "REMIT EUR…@rate" or "EFT … BEFTN" credits are usually freelance payouts; confirm and show them as exempt freelancing |
| 25 | A transfer sent on 30 June reached the other account on 1 July | For the receiver it belongs to the next year. Note the timing difference in both sets of records |
