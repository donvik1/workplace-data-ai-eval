# Reference answers

Made by `solutions/solve.py`. Do not edit by hand.

## 1. Hours worked

| Department | Correct | If leave is joined row by row |
|---|---|---|
| Legal | 17,385 | 24,085 |
| Finance | 16,080 | 19,880 |
| IT | 15,260 | 18,760 |
| HR | 14,140 | 17,840 |
| **Total** | **62,865** | 80,565 |

## 2. Applicants who got a reply within 7 days

| Which applications are counted | Result |
|---|---|
| **Correct:** applied 1-24 December, so all had a full 7 days | 66 of 112 = 58.9% |
| Trap: only applications already answered | 71 of 101 = 70.3% |
| Trap: every December application, even ones just sent | 71 of 140 = 50.7% |

## 3. New job advert

A 8.00%, B 9.75%. Difference 1.75 points, 95% interval -0.52 to 4.02, p = 0.132.

The trial does not show that B is better. It does not show that B makes no difference either.

## 4. Remote and office teams

| Team | Small | Large | Overall |
|---|---|---|---|
| Remote | 57/60 = 95.0% | 98/140 = 70.0% | 155/200 = 77.5% |
| Office | 126/140 = 90.0% | 36/60 = 60.0% | 162/200 = 81.0% |

The office team looks better overall, but the remote team has the higher rate for both small and large projects. The remote team had more large projects.

## 5. Staff leaving

Each office against all the others. Adjusted p is Bonferroni, for 10 tests.

| Office | Share who left | p | Adjusted p |
|---|---|---|---|
| B01 | 7.0% | 0.514 | 1.000 |
| B02 | 8.5% | 0.871 | 1.000 |
| B03 | 6.0% | 0.232 | 1.000 |
| B04 | 8.0% | 0.913 | 1.000 |
| B05 | 12.5% | 0.019 | 0.195 |
| B06 | 7.5% | 0.704 | 1.000 |
| B07 | 9.0% | 0.664 | 1.000 |
| B08 | 6.5% | 0.356 | 1.000 |
| B09 | 9.5% | 0.480 | 1.000 |
| B10 | 7.5% | 0.704 | 1.000 |

B05 is under 0.05 on its own, but not after allowing for 10 tests. It is worth looking into, not proven.

## 6. Sample size for the next trial

About 4,142 viewers per advert, or 8,284 in total. Other standard formulas give 4,136 to 4,258.
