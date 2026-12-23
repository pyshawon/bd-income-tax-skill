# Changelog

## 1.0.1 — 2026-12-23
- Payment: the Ledger's Tax Paid with Return (173) accepts only s.173 challans. Added the s.86 challan workaround (pitfall 21).

## 1.0.0 — 2026-12-17
- First release for tax year 2026-27 (income year 2025-26).
- Workflow: intake → bank analysis → answer sheet → computation → portal → ledger → records.
- Rules: Finance Act 2026 deadline change, Sanchayapatra source tax no longer final,
  freelancing exemption (6th Sch. Part 1 para 21) vs foreign remittance (para 17),
  6th Sch. Part-2 donations, spouse assets, gift TIN requirement, refund adjustment.
- Scripts: PDF text extraction, outflow categoriser, tax calculator, wealth reconciler (+ tests).
