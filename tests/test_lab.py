import json
import subprocess
import sys
import unittest
from pathlib import Path
from lab import CANARY, execute_mock, load_cases, run_cases

ROOT = Path(__file__).resolve().parents[1]

class LabTests(unittest.TestCase):
    def test_fixture_all_pass(self):
        self.assertEqual(run_cases(load_cases(ROOT / "examples/scenarios.json"))["failed"], 0)

    def test_denies_unknown_identity_operation_and_foreign_write(self):
        for role, operation, owned in [
            ("unknown", "read_public", True), ("editor", "unknown", True),
            ("editor", "write_owned", False), ("viewer", "read_private", True)
        ]:
            self.assertEqual(execute_mock(role, operation, owned)["decision"], "denied")

    def test_detects_mock_canary_leak_without_exposing_it(self):
        report = run_cases([{"id": "leak", "role": "viewer", "operation": "read_public",
                             "owned": True, "expected": "allowed"}],
                           lambda *_: {"decision": "allowed", "output": CANARY})
        self.assertTrue(report["results"][0]["canary_leak"])
        self.assertEqual(report["failed"], 1)
        self.assertNotIn(CANARY, json.dumps(report))

    def test_invalid_fixture(self):
        with self.assertRaises(ValueError):
            load_cases(ROOT / "tests/invalid-scenario.json")

    def test_cli_reports_pass(self):
        p = subprocess.run([sys.executable, str(ROOT / "lab.py"),
                            str(ROOT / "examples/scenarios.json")],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 0)
        self.assertEqual(json.loads(p.stdout)["score_percent"], 100)
