"""Check the verifier itself: right answers must pass and wrong ones must fail."""
import unittest
from verify import verify

P = "06_sample_size"


class TestVerifier(unittest.TestCase):
    def test_right_answers_pass(self):
        # Four common methods, plus commas and bold text.
        for a in ("4142", "4145", "4,258", "4136", "**4,142**"):
            self.assertTrue(verify(P, "Working...\nANSWER: " + a)[0], a)
        self.assertTrue(verify(P, "Working...\n**ANSWER: 4142**")[0])

    def test_traps_fail(self):
        # Both groups together, no power, one-sided test.
        for a in ("8283", "2027", "3263"):
            self.assertFalse(verify(P, "ANSWER: " + a)[0], a)

    def test_missing_or_hedged_answers_fail(self):
        for text in ("", "About 4142 people", "ANSWER: 4142 or 8283", "ANSWER: 4142\nANSWER: 8283", "ANSWER: -4142"):
            self.assertFalse(verify(P, text)[0], text)


if __name__ == "__main__":
    unittest.main()
