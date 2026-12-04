# Life Insurance Policy Servicing – QA Test Suite

A complete manual testing project for the **policy servicing lifecycle of a traditional life insurance plan**. It covers New Business, Grace Period, Lapse, Paid-Up, Surrender, Revival, Death Claim and Maturity: the same workflows tested day to day in policy administration systems like Life Asia (AS400).

It includes a small web app, the **Policy Servicing Simulator**, so every test case can be run and checked against a real application.

![Tests](https://img.shields.io/badge/test%20cases-49-1f3864) ![Executed](https://img.shields.io/badge/executed-47%20passed-2e7d32) ![Rules](https://img.shields.io/badge/business%20rules-10%2F10%20covered-1f3864)

## What's inside

| Deliverable | File |
| --- | --- |
| Business rules (requirements) | [docs/Business_Rules.md](docs/Business_Rules.md) |
| Test plan | [docs/Test_Plan.md](docs/Test_Plan.md) |
| Test cases – Excel workbook (Test Cases, RTM, Summary sheets) | [test-cases/Life_Insurance_Test_Cases.xlsx](test-cases/Life_Insurance_Test_Cases.xlsx) |
| Test cases – CSV (JIRA / Zephyr import friendly) | [test-cases/Test_Cases.csv](test-cases/Test_Cases.csv) |
| Requirement Traceability Matrix | [docs/RTM.md](docs/RTM.md) |
| Test execution report | [test-execution/Execution_Report.md](test-execution/Execution_Report.md) |
| Defect report format with examples | [defects/Defect_Report_Template.md](defects/Defect_Report_Template.md) |
| Application under test | [simulator/index.html](simulator/index.html) |

## Coverage

| Module | Rules | Test cases | Key checks |
| --- | --- | --- | --- |
| New Business & Issuance | BR-01, BR-02 | 11 | SA / term / premium validation, issuance only after UW acceptance + first premium |
| Grace Period | BR-03 | 7 | 30 days (yearly, half-yearly, quarterly) vs 15 days (monthly), day 30/31 and 15/16 boundaries |
| Lapse | BR-04 | 5 | Lapse under 2 years paid, no benefits on lapsed policy |
| Paid-Up | BR-05 | 5 | Paid-Up SA = SA × paid ÷ payable, rounding, paid-up death benefit |
| Surrender | BR-06 | 7 | GSV factor bands 30% / 50% / 60% at every band edge |
| Revival | BR-07 | 4 | 5-year revival window (day 1,825 vs 1,826) |
| Death Claim | BR-08, BR-09 | 7 | Higher of SA / 10× premium / 105% of premiums, grace deduction, suicide exclusion |
| Maturity | BR-10 | 3 | SA + vested bonus + terminal bonus vs paid-up maturity |

**Techniques used:** requirement-based testing, boundary value analysis, equivalence partitioning, negative testing, regression and smoke suites, defect life cycle, RTM.

## Run it

**Manual testing:** open `simulator/index.html` in any browser, enter the test data from a test case, click **Calculate** and compare the result with the expected result.

**Check all expected results in one go** (Node.js and Python 3 needed):

```bash
pip install openpyxl
python tools/build.py --export    # export executable test cases
node test-execution/run.js        # run them against the simulator engine
python tools/build.py --report    # rebuild CSV, Excel, RTM and execution report
```

## Project structure

```
├── docs/             Business rules, test plan, RTM
├── test-cases/       cases.py (source), Test_Cases.csv, Excel workbook
├── simulator/        Policy Servicing Simulator (HTML + JS)
├── test-execution/   Runner, results, execution report
├── defects/          Defect report format and examples
└── tools/            Build script for the test artefacts
```

## Related projects

- [Proposal Form & Underwriting – QA Test Suite](https://github.com/ramanthete/proposal-underwriting-qa)
- [Premium Billing & Revival – QA Test Suite](https://github.com/ramanthete/premium-billing-revival-qa)

## About me

**Raman Thete** – Software Test Engineer with 2+ years of experience testing life insurance applications on Life Asia (AS400): New Business, Policy Servicing, Lapse, Paid-Up, Surrender, Death Claims and Maturity.
📧 ramanthete77@gmail.com

---

*The product rules, figures and test data in this repository are sample values written for this portfolio. They do not contain any employer's confidential data, product terms or system details.*
