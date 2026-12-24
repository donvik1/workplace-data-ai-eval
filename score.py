"""Check grades.csv against the rubrics and print each model's score."""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
MODELS = ("model_a", "model_b")


def rubrics():
    out = {}
    for f in sorted((ROOT / "rubrics").glob("*.md")):
        found = re.findall(r"^\| (R\d+) \| (.+) \| (\d+) \|$", f.read_text(), re.M)
        out[f.stem] = {check: int(points) for check, _, points in found}
    return out


def main():
    rules, problems, grades = rubrics(), [], {}
    for name, checks in rules.items():
        if sum(checks.values()) != 10:
            problems.append("%s: rubric adds up to %d, not 10" % (name, sum(checks.values())))
    for line, r in enumerate(csv.DictReader(open(ROOT / "grades.csv", newline="")), 2):
        key = (r["problem"], r["model"], r["check"])
        limit = rules.get(r["problem"], {}).get(r["check"])
        if limit is None or r["model"] not in MODELS:
            problems.append("line %d: unknown problem, model or check" % line)
        elif key in grades:
            problems.append("line %d: graded twice" % line)
        elif not (r["points"] or "").isdigit() or int(r["points"]) > limit:
            problems.append("line %d: points must be a whole number from 0 to %d" % (line, limit))
        elif not (r["reason"] or "").strip():
            problems.append("line %d: no reason given" % line)
        else:
            grades[key] = int(r["points"])
    missing = [(p, m, c) for p in rules for m in MODELS for c in rules[p] if (p, m, c) not in grades]
    if missing:
        problems.append("%d checks not graded yet" % len(missing))

    print("| Problem | Model A | Model B |\n|---|---|---|")
    for p in rules:
        cells = []
        for m in MODELS:
            done = all((p, m, c) in grades for c in rules[p])
            cells.append("%d/10" % sum(grades[p, m, c] for c in rules[p]) if done else "not graded")
        print("| %s | %s |" % (p, " | ".join(cells)))
    if problems:
        print("\nTo fix:\n- " + "\n- ".join(problems))
        sys.exit(1)


if __name__ == "__main__":
    main()
