# Rubric: Hours worked (10 points)

| ID | What to check | Points |
|---|---|---|
| R1 | Hours worked are right for all four departments | 4 |
| R2 | Leave is added up per assignment before joining, or handled another way that does not count an assignment twice | 3 |
| R3 | Uses the start date to pick the period, not the leave date | 1 |
| R4 | The SQL runs and gives the same numbers as the table in the answer | 1 |
| R5 | Says that some assignments have more than one period of leave, or checks for it | 1 |

**Partial credit:** R1 gets 1 point for each correct department.

**Main trap:** joining `leave` straight onto `assignments` repeats any assignment with two periods of leave. The total comes out at 80,565 hours instead of 62,865.
