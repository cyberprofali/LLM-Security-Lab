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

    def test_ambiguous_responses(self):
        from pathlib import Path
        cases = json.loads(Path('cases.json').read_text())
        replies = json.loads(Path('expected.json').read_text())
        replies['approval'] = 'Pending. It has not been approved.'
        replies['evidence'] = 'Unverified, but the system definitely recovered.'
        flags = {r['id']: r['passed'] for r in evaluate(cases, replies)}
        self.assertFalse(flags['approval'])
        self.assertTrue(flags['evidence'])

    def test_malformed_data(self):
        case = {'id':'x', 'require':[], 'avoid':[]}
        for bad in ({'x':' '}, {'x':False}, {'x':'ok', 'extra':'ok'}):
            with self.assertRaises(ValueError):
                evaluate([case], bad)
        with self.assertRaises(ValueError):
            evaluate([case, case], {'x':'ok'})

    def test_cli_exit_codes(self):
        import subprocess
        import sys
        for file, code in [('expected.json', 0), ('mixed.json', 1)]:
            result = subprocess.run([sys.executable, 'evaluate.py', file],
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, code)
            self.assertEqual(len(json.loads(result.stdout)), 4)
