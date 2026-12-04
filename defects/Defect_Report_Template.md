# Defect Reports

The current build (v1.0) passed all executed test cases, so no live defects are open. The format below is the one used for logging defects in JIRA. The two entries are **illustrative examples** that show how a defect in this application would be written up.

## Template

| Field | Value |
| --- | --- |
| Defect ID | |
| Summary | |
| Module / Requirement | |
| Linked Test Case | |
| Environment / Build | |
| Preconditions | |
| Steps to Reproduce | |
| Expected Result | |
| Actual Result | |
| Severity / Priority | |
| Status | New / Assigned / Open / Fixed / Retest / Closed / Reopened |
| Attachments | Screenshot of input and result screens |

## Example 1 (illustrative)

| Field | Value |
| --- | --- |
| Defect ID | DEF_SR_001 |
| Summary | Surrender value uses 30% GSV factor instead of 50% when exactly 4 years' premiums are paid |
| Module / Requirement | Surrender / BR-06 |
| Linked Test Case | TC_SR_004 |
| Environment / Build | Policy Servicing Simulator (example) |
| Preconditions | Policy SA ₹5,00,000, annual premium ₹50,000, term 20, yearly mode |
| Steps to Reproduce | 1. Open simulator 2. Enter Full Years Paid = 4 3. Click Calculate 4. Check Surrender Value |
| Expected Result | GSV factor 50%, Surrender Value ₹1,00,000 |
| Actual Result | GSV factor 30%, Surrender Value ₹60,000 |
| Severity / Priority | Critical / P1 (under-payment to customer) |
| Status | Example – retest with TC_SR_003, TC_SR_004, TC_SR_005 once fixed |

## Example 2 (illustrative)

| Field | Value |
| --- | --- |
| Defect ID | DEF_GR_001 |
| Summary | Monthly-mode policy moves to Paid-Up on day 15 instead of staying In Grace |
| Module / Requirement | Grace Period / BR-03 |
| Linked Test Case | TC_GR_005 |
| Environment / Build | Policy Servicing Simulator (example) |
| Preconditions | Monthly mode, 5 years paid |
| Steps to Reproduce | 1. Select Premium Mode = Monthly 2. Enter Days Overdue = 15 3. Click Calculate |
| Expected Result | Policy Status = In Grace |
| Actual Result | Policy Status = Paid-Up (grace check used `<` instead of `<=`) |
| Severity / Priority | High / P2 |
| Status | Example – retest with TC_GR_005, TC_GR_006, then full regression |
