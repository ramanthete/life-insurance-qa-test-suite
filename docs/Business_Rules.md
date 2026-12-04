# Business Rules – Sample Endowment Product

> Sample rules written for test practice. They follow common Indian life insurance practice for traditional (non-linked, participating) plans, but they are **not** any insurer's actual product terms.

## Product parameters

| Parameter | Value |
| --- | --- |
| Plan type | Traditional endowment, participating (with bonus) |
| Sum Assured (SA) | Minimum ₹1,00,000 |
| Policy term (= premium paying term) | 10 to 30 years |
| Premium modes | Yearly, Half-Yearly, Quarterly, Monthly |

## Rules

| ID | Area | Rule |
| --- | --- | --- |
| BR-01 | New Business | Proposal is rejected if SA < ₹1,00,000, term outside 10–30 years, or premium ≤ 0. |
| BR-02 | Policy Issuance | Policy number is generated only after underwriting decision = Accepted and first premium is received. |
| BR-03 | Grace Period | 30 days from the premium due date for Yearly, Half-Yearly and Quarterly modes; 15 days for Monthly mode. Policy stays in force during grace. |
| BR-04 | Lapse | If the premium is unpaid after the grace period **and** fewer than 2 full years' premiums are paid, the policy status becomes **Lapsed**. No benefit is payable on a lapsed policy. |
| BR-05 | Paid-Up | If the premium is unpaid after the grace period **and** at least 2 full years' premiums are paid, the policy becomes **Paid-Up**. Paid-Up SA = SA × (years paid ÷ policy term), rounded to the nearest rupee. Vested bonus stays attached; no future bonus is added. |
| BR-06 | Surrender | Surrender is allowed after 2 full years' premiums. Surrender Value = GSV factor × total premiums paid. GSV factor: 2–3 years paid = 30%, 4–7 years = 50%, 8+ years = 60%. Below 2 years, surrender value = 0. |
| BR-07 | Revival | A Lapsed or Paid-Up policy can be revived within 5 years (1,825 days) of the first unpaid premium. |
| BR-08 | Death Claim | In force / fully paid: higher of SA, 10 × annual premium, or 105% of total premiums paid, plus vested bonus. In grace: same benefit minus the one unpaid modal premium. Paid-Up: Paid-Up SA + vested bonus. Lapsed: nil. |
| BR-09 | Suicide Exclusion | Death by suicide within 12 months of policy start: 80% of total premiums paid is payable instead of the death benefit. |
| BR-10 | Maturity | Fully paid policy: SA + vested bonus + terminal bonus. Paid-Up policy: Paid-Up SA + vested bonus (no terminal bonus). Lapsed policy: nil. |

## Worked examples (SA ₹5,00,000 · annual premium ₹50,000 · term 20 years)

| Situation | Calculation | Result |
| --- | --- | --- |
| 5 years paid, premium 45 days overdue | Paid-Up SA = 5,00,000 × 5 ÷ 20 | ₹1,25,000 |
| Surrender after 5 years | 50% × 2,50,000 | ₹1,25,000 |
| Surrender after 10 years | 60% × 5,00,000 | ₹3,00,000 |
| Death, in force, 5 years paid, bonus ₹40,000 | max(5,00,000, 5,00,000, 2,62,500) + 40,000 | ₹5,40,000 |
| Maturity, fully paid, bonus ₹3,20,000, terminal bonus ₹50,000 | 5,00,000 + 3,20,000 + 50,000 | ₹8,70,000 |
