# Test Plan – Life Insurance Policy Servicing

| Item | Detail |
| --- | --- |
| Project | Life Insurance Policy Servicing – QA Test Suite |
| Application under test | Policy Servicing Simulator v1.0 (`simulator/`) plus two documented policy-admin-system issuance flows |
| Reference | [Business_Rules.md](Business_Rules.md) (BR-01 to BR-10) |
| Prepared by | Raman Thete |

## 1. Objective
Verify that policy status changes and benefit calculations for a sample traditional endowment product follow the business rules for New Business, Grace Period, Lapse, Paid-Up, Surrender, Revival, Death Claim and Maturity.

## 2. Scope
**In scope**
- Proposal validation (sum assured, term, premium, years paid, premium mode)
- Policy issuance conditions (underwriting decision + first premium)
- Grace period by premium mode and status transitions (In Force → In Grace → Lapsed / Paid-Up)
- Paid-Up sum assured, surrender value (GSV factor bands), revival window
- Death claim (in force, in grace, paid-up, lapsed, suicide exclusion) and maturity payouts

**Out of scope**
- Premium rating / underwriting medical rules, tax (GST, TDS), unit-linked products, payment gateway, performance and security testing

## 3. Test approach
| Technique | Where it is used |
| --- | --- |
| Requirement-based functional testing | Every rule BR-01 to BR-10 mapped in the [RTM](RTM.md) |
| Boundary value analysis | SA 99,999 / 1,00,000; term 9/10/30/31; grace day 30/31 and 15/16; years paid 1/2, 3/4, 7/8; revival day 1,825/1,826; suicide month 11/12 |
| Equivalence partitioning | Premium modes; policy status classes; GSV factor bands |
| Negative testing | Invalid inputs; benefits on lapsed policies; revival on in-force policies |
| Regression | Full suite re-run on every change to `simulator/policy.js` |

## 4. Test levels and types
Functional, System, Regression, Smoke (TC_NB_001, TC_GR_001, TC_PU_002, TC_SR_004, TC_DC_001, TC_MT_001), Sanity, Re-testing of fixed defects, GUI checks on the simulator screen.

## 5. Entry criteria
- Business rules signed off
- Build deployed and opening in the browser
- Test data prepared (base policy: SA ₹5,00,000, annual premium ₹50,000, term 20 years, yearly mode)

## 6. Exit criteria
- 100% of planned test cases executed (or documented as not executable in this environment)
- No open Critical/High defects
- Execution report and RTM published

## 7. Defect management
Defects are logged with ID, summary, steps, expected vs actual, severity, priority and status, and follow the defect life cycle: New → Assigned → Open → Fixed → Retest → Closed (or Reopened). Format: [Defect_Report_Template.md](../defects/Defect_Report_Template.md).

| Severity | Meaning |
| --- | --- |
| Critical | Wrong payout amount or wrong policy status |
| High | Rule applied at the wrong boundary |
| Medium | Wrong or missing validation message |
| Low | Cosmetic / label issue |

## 8. Deliverables
Test plan, business rules, test scenarios and test cases (CSV + Excel), RTM, defect reports, execution report.

## 9. Risks
| Risk | Mitigation |
| --- | --- |
| Rules misread (e.g. "2 full years" boundary) | Boundary cases on both sides of every limit |
| Rounding differences in payouts | Explicit rounding rule and test (TC_PU_004) |
