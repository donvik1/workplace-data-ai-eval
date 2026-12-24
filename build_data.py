"""Build the made-up public health data. Same seed, same data, every time."""
import csv, random
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).parent / "data"
SNAPSHOT = date(2025, 12, 31)
VACCINES = ["Measles", "Polio", "Tetanus", "HPV"]


def write(name, header, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def vaccines(rng):
    deliveries, losses = [], []
    for delivery_id in range(1, 601):
        day = date(2025, 7, 1) + timedelta(days=rng.randrange(184))
        doses = rng.choices([100, 200, 300, 600], [55, 20, 15, 10])[0]
        deliveries.append([delivery_id, day, rng.choice(VACCINES), doses])
        # Losses from bigger deliveries are sometimes reported in two parts.
        if doses >= 200 and rng.random() < 0.35:
            reports = 2
        else:
            reports = 1 if rng.random() < 0.15 else 0
        for _ in range(reports):
            found = day + timedelta(days=rng.randint(2, 25))
            if found <= SNAPSHOT:
                losses.append([len(losses) + 1, delivery_id, found, rng.randrange(5, 45, 5)])
    write("deliveries.csv", ["delivery_id", "delivery_date", "vaccine", "doses"], deliveries)
    write("losses.csv", ["report_id", "delivery_id", "report_date", "doses_lost"], losses)


def referrals(rng):
    rows = []
    for referral_id in range(1, 141):
        referred = date(2025, 12, 1) + timedelta(days=rng.randrange(31))
        seen = referred + timedelta(days=rng.choices([2, 4, 6, 9, 13, 20], [18, 22, 20, 18, 12, 10])[0])
        rows.append([referral_id, referred, seen if seen <= SNAPSHOT else ""])
    write("referrals.csv", ["referral_id", "referred_date", "seen_date"], rows)


def counts():
    write("reminder_trial.csv", ["letter", "invited", "attended"], [["A", 1200, 96], ["B", 1200, 117]])
    write("hospital_recovery.csv", ["hospital", "severity", "patients", "recovered"], [
        ["H1", "mild", 60, 57], ["H1", "severe", 140, 98],
        ["H2", "mild", 140, 126], ["H2", "severe", 60, 36]])
    infected = [14, 17, 12, 16, 25, 15, 18, 13, 19, 15]
    write("infections.csv", ["hospital", "operations", "infections"],
          [["H%02d" % (i + 1), 200, n] for i, n in enumerate(infected)])


if __name__ == "__main__":
    rng = random.Random(2025)
    vaccines(rng)
    referrals(rng)
    counts()
    print("Data written to", OUT)
