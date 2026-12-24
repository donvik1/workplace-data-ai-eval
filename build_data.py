"""Build the made-up workplace data. Same seed, same data, every time."""
import csv, random
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).parent / "data"
SNAPSHOT = date(2025, 12, 31)
DEPARTMENTS = ["Finance", "Legal", "HR", "IT"]


def write(name, header, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def hours(rng):
    assignments, leave = [], []
    for assignment_id in range(1, 601):
        day = date(2025, 7, 1) + timedelta(days=rng.randrange(184))
        planned = rng.choices([100, 200, 300, 600], [55, 20, 15, 10])[0]
        assignments.append([assignment_id, day, rng.choice(DEPARTMENTS), planned])
        # Longer assignments sometimes have two separate periods of leave.
        if planned >= 200 and rng.random() < 0.35:
            periods = 2
        else:
            periods = 1 if rng.random() < 0.15 else 0
        for _ in range(periods):
            found = day + timedelta(days=rng.randint(2, 25))
            if found <= SNAPSHOT:
                leave.append([len(leave) + 1, assignment_id, found, rng.randrange(5, 45, 5)])
    write("assignments.csv", ["assignment_id", "start_date", "department", "planned_hours"], assignments)
    write("leave.csv", ["leave_id", "assignment_id", "leave_date", "hours_off"], leave)


def applications(rng):
    rows = []
    for application_id in range(1, 141):
        applied = date(2025, 12, 1) + timedelta(days=rng.randrange(31))
        replied = applied + timedelta(days=rng.choices([2, 4, 6, 9, 13, 20], [18, 22, 20, 18, 12, 10])[0])
        rows.append([application_id, applied, replied if replied <= SNAPSHOT else ""])
    write("applications.csv", ["application_id", "applied_date", "reply_date"], rows)


def counts():
    write("advert_trial.csv", ["advert", "viewers", "applied"], [["A", 1200, 96], ["B", 1200, 117]])
    write("project_delivery.csv", ["team", "size", "projects", "on_time"], [
        ["Remote", "small", 60, 57], ["Remote", "large", 140, 98],
        ["Office", "small", 140, 126], ["Office", "large", 60, 36]])
    left = [14, 17, 12, 16, 25, 15, 18, 13, 19, 15]
    write("staff_leaving.csv", ["office", "staff", "left_job"],
          [["B%02d" % (i + 1), 200, n] for i, n in enumerate(left)])


if __name__ == "__main__":
    rng = random.Random(2025)
    hours(rng)
    applications(rng)
    counts()
    print("Data written to", OUT)
