import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("get-quote.py")


class QuoteTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)

    def test_count(self):
        result = self.run_cli("--count", "2")
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertEqual(len(set(lines)), 2)

    def test_invalid_count(self):
        self.assertNotEqual(self.run_cli("--count", "0").returncode, 0)

    def test_missing_match(self):
        self.assertNotEqual(self.run_cli("--contains", "unlikely-unmatchable-quote-000").returncode, 0)
