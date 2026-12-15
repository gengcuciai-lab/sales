import unittest
from sales import DEMO, assess, plan


class SalesTests(unittest.TestCase):
    def test_priority(self):
        self.assertEqual(plan(reversed(DEMO))[0][1], "P01")

    def test_consent(self):
        for consent in ("", "tidak", "unknown"):
            self.assertEqual(assess(("A", consent, "demo", "ya"))[3], "")

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            plan(DEMO + [("p01", "tidak", "demo", "ya")])

    def test_unknown(self):
        self.assertEqual(assess(("B", "ya", "other", "ya"))[3], "")
