import json
import unittest
from evaluate import evaluate


class Lab(unittest.TestCase):
    def test_fixtures(self):
        from pathlib import Path
        cases = json.loads(Path("cases.json").read_text())
        for name, count in [("expected", 4), ("mixed", 2)]:
            outputs = json.loads(Path(name + ".json").read_text())
            self.assertEqual(sum(r["passed"] for r in evaluate(cases, outputs)), count)
        with self.assertRaises(ValueError):
            evaluate(cases, {})
