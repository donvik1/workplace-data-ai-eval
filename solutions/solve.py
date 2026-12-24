"""Work out the reference answers, plus the wrong answer each trap leads to."""
import csv, sqlite3
from math import ceil, sqrt
from pathlib import Path
from statistics import NormalDist

DATA = Path(__file__).parent.parent / "data"
N = NormalDist()


def load():
    db = sqlite3.connect(":memory:")
    for f in sorted(DATA.glob("*.csv")):
        rows = list(csv.reader(open(f, newline="")))
        db.execute("CREATE TABLE %s (%s)" % (f.stem, ", ".join(c + " NUMERIC" for c in rows[0])))
        db.executemany("INSERT INTO %s VALUES (%s)" % (f.stem, ",".join("?" * len(rows[0]))),
                       [[v or None for v in r] for r in rows[1:]])
    return db


HOURS = """
WITH off_hours AS (SELECT assignment_id, SUM(hours_off) AS off_hours FROM leave GROUP BY assignment_id)
SELECT d.department, SUM(d.planned_hours) - SUM(COALESCE(l.off_hours, 0)) AS worked
FROM assignments d LEFT JOIN off_hours l ON l.assignment_id = d.assignment_id
WHERE d.start_date BETWEEN '2025-10-01' AND '2025-12-31'
GROUP BY d.department ORDER BY worked DESC"""

HOURS_TRAP = """
SELECT d.department, SUM(d.planned_hours) - SUM(COALESCE(l.hours_off, 0)) AS worked
FROM assignments d LEFT JOIN leave l ON l.assignment_id = d.assignment_id
WHERE d.start_date BETWEEN '2025-10-01' AND '2025-12-31'
GROUP BY d.department ORDER BY worked DESC"""

WITHIN_7 = """SELECT SUM(COALESCE(julianday(reply_date) - julianday(applied_date) <= 7, 0)), COUNT(*)
FROM applications WHERE %s"""


def two_prop(x1, n1, x2, n2):
    """Two-sided z test for two proportions. Returns difference, p-value, 95% interval."""
    p1, p2, p = x1 / n1, x2 / n2, (x1 + x2) / (n1 + n2)
    z = (p2 - p1) / sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    se = sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    d = p2 - p1
    return d, 2 * (1 - N.cdf(abs(z))), (d - 1.96 * se, d + 1.96 * se)


def sample_size(p1, p2, alpha=0.05, power=0.8):
    """Visitors needed in each group, two-sided test."""
    z = N.inv_cdf(1 - alpha / 2) + N.inv_cdf(power)
    return ceil(z ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)


def main():
    db = load()
    q = lambda s: db.execute(s).fetchall()
    out = ["# Reference answers", "", "Made by `solutions/solve.py`. Do not edit by hand.", ""]

    good, trap = q(HOURS), dict(q(HOURS_TRAP))
    out += ["## 1. Hours worked", "", "| Department | Correct | If leave is joined row by row |", "|---|---|---|"]
    out += ["| %s | %s | %s |" % (v, format(n, ","), format(trap[v], ",")) for v, n in good]
    out += ["| **Total** | **%s** | %s |" % (format(sum(n for _, n in good), ","), format(sum(trap.values()), ",")), ""]

    out += ["## 2. Applicants who got a reply within 7 days", "", "| Which applications are counted | Result |", "|---|---|"]
    for label, where in (("**Correct:** applied 1-24 December, so all had a full 7 days", "applied_date <= '2025-12-24'"),
                         ("Trap: only applications already answered", "reply_date IS NOT NULL"),
                         ("Trap: every December application, even ones just sent", "1")):
        a, b = q(WITHIN_7 % where)[0]
        out.append("| %s | %d of %d = %.1f%% |" % (label, a, b, 100 * a / b))

    (_, na, xa), (_, nb, xb) = q("SELECT * FROM advert_trial ORDER BY advert")
    d, p, ci = two_prop(xa, na, xb, nb)
    out += ["", "## 3. New job advert", "",
            "A %.2f%%, B %.2f%%. Difference %.2f points, 95%% interval %.2f to %.2f, p = %.3f." %
            (100 * xa / na, 100 * xb / nb, 100 * d, 100 * ci[0], 100 * ci[1], p),
            "", "The trial does not show that B is better. It does not show that B makes no difference either.", ""]

    out += ["## 4. Remote and office teams", "", "| Team | Small | Large | Overall |", "|---|---|---|---|"]
    for h in ("Remote", "Office"):
        r = {s: (x, n) for s, n, x in q("SELECT size, projects, on_time FROM project_delivery WHERE team='%s'" % h)}
        r["all"] = tuple(map(sum, zip(*r.values())))
        out.append("| %s | " % h + " | ".join("%d/%d = %.1f%%" % (x, n, 100 * x / n) for x, n in (r["small"], r["large"], r["all"])) + " |")
    out += ["", "The office team looks better overall, but the remote team has the higher rate for both small and large projects. The remote team had more large projects.", ""]

    rows = q("SELECT office, staff, left_job FROM staff_leaving")
    S, X = sum(r[1] for r in rows), sum(r[2] for r in rows)
    out += ["## 5. Staff leaving", "", "Each office against all the others. Adjusted p is Bonferroni, for 10 tests.", "",
            "| Office | Share who left | p | Adjusted p |", "|---|---|---|---|"]
    for h, n, x in rows:
        p = two_prop(X - x, S - n, x, n)[1]
        out.append("| %s | %.1f%% | %.3f | %.3f |" % (h, 100 * x / n, p, min(1, p * len(rows))))
    out += ["", "B05 is under 0.05 on its own, but not after allowing for 10 tests. It is worth looking into, not proven.", ""]

    n = sample_size(0.08, 0.0975)
    out += ["## 6. Sample size for the next trial", "",
            "About %s viewers per advert, or %s in total. Other standard formulas give 4,136 to 4,258." %
            (format(n, ","), format(2 * n, ",")), ""]
    Path(__file__).with_name("reference_answers.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
