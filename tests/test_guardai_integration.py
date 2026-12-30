"""Integra a suíte GuardAI à CI da coleção sem alterar os demais laboratórios."""
import pathlib
import subprocess
import sys
import unittest


class GuardAIIntegration(unittest.TestCase):
    def test_guardai_suite(self):
        root = pathlib.Path(__file__).resolve().parents[1] / "labs" / "guardai"
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
            cwd=root, capture_output=True, text=True, timeout=60
        )
        print(result.stdout + result.stderr)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
