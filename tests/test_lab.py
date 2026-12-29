import unittest
from collections import Counter
from src.lab import Event, Policy, run

class LabTests(unittest.TestCase):
    def test_baseline_accepts_valid(self):
        self.assertEqual(Policy(False).evaluate(Event('a','x',True)), 'accepted')
    def test_invalid_denied(self):
        self.assertEqual(Policy(True).evaluate(Event('a','x')), 'denied')
    def test_account_limit(self):
        p = Policy(True)
        for source in ('x','y','z'):
            p.evaluate(Event('a',source))
        self.assertEqual(p.evaluate(Event('a','w',True)), 'rate_limited')
    def test_source_limit(self):
        p = Policy(True)
        for account in ('a','b','c','d'):
            p.evaluate(Event(account,'x'))
        self.assertEqual(p.evaluate(Event('e','x',True)), 'rate_limited')
    def test_mfa(self):
        self.assertEqual(Policy(True).evaluate(Event('a','x',True)), 'mfa_required')
    def test_complete_matrix(self):
        rows = run()
        self.assertEqual(len(rows),48)
        self.assertEqual(sum(r[-1]=='accepted' for r in rows if r[1]=='protected'),0)
        self.assertEqual(sum(r[-1]=='mfa_required' for r in rows if r[1]=='protected'),4)
        self.assertEqual(Counter(r[-1] for r in rows if r[1]=='protected' and r[2]!=6), {'denied':14,'rate_limited':6})
    def test_independent_execution(self):
        self.assertEqual(run(),run())

if __name__ == '__main__':
    unittest.main()
