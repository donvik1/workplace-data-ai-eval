"""A verifier: checks a model's final answer automatically, with no human judgement.

It looks for one line such as "ANSWER: 4142" and passes it if the number is in the
accepted range. It checks the final answer only. The rubric covers the working.
"""
import re
from pathlib import Path

ROOT = Path(__file__).parent

# Accepted range for each problem.
# 06: common formulas give 4,136 to 4,258, so any of those methods should pass.
CHECKS = {
    "06_sample_size": (4100, 4300),
}

LINE = re.compile(r"^[\s*`]*ANSWER:[\s*`]*(\d[\d,]*(?:\.\d+)?)[\s*`]*$", re.M)


def verify(problem, text):
    """Return (passed, reason)."""
    found = LINE.findall(text)
    if len(found) != 1:
        return False, "expected one ANSWER line, found %d" % len(found)
    value = float(found[0].replace(",", ""))
    low, high = CHECKS[problem]
    if low <= value <= high:
        return True, "%g is in the accepted range" % value
    return False, "%g is outside %g to %g" % (value, low, high)


if __name__ == "__main__":
    for problem in CHECKS:
        for model in ("model_a", "model_b"):
            text = (ROOT / "responses" / model / (problem + ".md")).read_text()
            if text.startswith("TODO"):
                print("%s %s: no answer saved yet" % (problem, model))
            else:
                passed, reason = verify(problem, text)
                print("%s %s: %s (%s)" % (problem, model, "PASS" if passed else "FAIL", reason))
