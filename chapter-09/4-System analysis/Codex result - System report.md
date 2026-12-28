# System report | Commissions, December 2026

**A net shortfall of $1,370.77** under the January 2026 policy. Three salespeople are $1,409.17 short, and Rami was credited $38.40 too much. “Paid” here is the output of running `commission.py` on 384 orders; there is no statement proving the actual transfer.

## 1. Effect of applying the policy, in dollars

| The policy (line) | What the system does | Program line | Effect |
|---|---|---:|---:|
| Round the total once, to the nearest cent (7) | Drops the fraction of a dollar from every order’s commission | 19 | +138.79 |
| 3% for everyone (3) | Gives Rami a special rate of 4.5% | 16–19 | −366.27 |
| Exclude every return (4) | Excludes only card returns | 13–15 | −213.69 |
| Full commission on the amount after the discount (5) | Excludes the order if the discount is above 5% | 11–12 | +814.86 |
| The whole month (3) | Accepts December up to the 30th, without checking the year | 4, 7–9 | +497.08 |
| A bonus of 500 for reaching 50,000 or more (6) | Requires more than 60,000, so Layla misses the bonus although she reached 55,082.50 | 15, 21–22 | +500.00 |
| **Total** | | | **+1,370.77** |

The changes were applied cumulatively, in the order of the table. Each effect is the difference between two successive results, in cents for each salesperson, and the differences are then added. The split between effects changes with the order, while the total stays the same. All the orders are from December 2026, so the whole date effect comes from the 31st.

## 2. Each salesperson’s account, in dollars

| Salesperson | Paid, according to the system | Due | Due minus paid |
|---|---:|---:|---:|
| Rami | 1,079.00 | 1,040.60 | −38.40 |
| Kareem | 619.00 | 950.45 | +331.45 |
| Layla | 1,288.00 | 2,152.48 | +864.48 |
| Hiba | 2,645.00 | 2,858.24 | +213.24 |
| **Total** | **5,631.00** | **7,001.77** | **+1,370.77** |

## 3. Rules not mentioned in the policy, and whom we ask

- **Mona, who approves, and human resources:** is there written approval for Rami’s rate, or for changing the bonus threshold?
- **Finance and sales operations:** what is the basis for the discount limit, for treating payment methods of returns differently, and for dropping fractions of a dollar?
- **The person responsible for the system:** why was December fixed without a year, and why was the 31st excluded? How are identical names and repeated orders checked when totals are added (6, 10, 15)?

## 4. What we do not know

The policy does not say what the bonus threshold is based on, or how half a cent is settled. We used net sales after discounts and without returns, and rounded half a cent up for Rami and Layla. We do not know how later returns are assigned to months, or whether there are adjustments outside the system.
