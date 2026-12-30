import ast
import importlib.util
import pathlib
import sqlite3
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fixed = load_module("guardai_fixed", ROOT / "app.py")
before = load_module("guardai_before", ROOT / "examples/vulnerable/app.py")


class LoginRegression(unittest.TestCase):
    def setUp(self):
        self.conn = fixed.create_lab_db()
        self.addCleanup(self.conn.close)

    def test_baseline_valid(self):
        self.assertTrue(before.login(self.conn, "alice", "demo-only"))

    def test_baseline_invalid(self):
        self.assertFalse(before.login(self.conn, "alice", "wrong"))

    def test_baseline_apostrophe_breaks_sql(self):
        with self.assertRaises(sqlite3.OperationalError):
            before.login(self.conn, "d'angelo", "demo-only-2")

    def test_fixed_valid(self):
        self.assertTrue(fixed.login(self.conn, "alice", "demo-only"))

    def test_fixed_wrong_password(self):
        self.assertFalse(fixed.login(self.conn, "alice", "wrong"))

    def test_fixed_unknown_user(self):
        self.assertFalse(fixed.login(self.conn, "unknown", "demo-only"))

    def test_fixed_legitimate_apostrophe(self):
        self.assertTrue(fixed.login(self.conn, "d'angelo", "demo-only-2"))

    def test_fixed_special_characters_are_data(self):
        for value in ("'", '"', "a;b", "100%", "a\\b", "ç", ""):
            with self.subTest(value=value):
                self.assertFalse(fixed.login(self.conn, value, value))

    def test_fixed_preserves_rows(self):
        fixed.login(self.conn, "'", "'")
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM users").fetchone()[0], 2)

    def test_fixed_binds_parameters(self):
        tree = ast.parse((ROOT / "app.py").read_text())
        fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "login")
        calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "execute"]
        self.assertEqual(len(calls), 1)
        self.assertIsInstance(calls[0].args[0], ast.Constant)
        self.assertEqual(calls[0].args[0].value.count("?"), 2)
        self.assertIsInstance(calls[0].args[1], ast.Tuple)
        self.assertEqual([n.id for n in calls[0].args[1].elts], ["username", "password"])


class AgentContract(unittest.TestCase):
    def test_registration(self):
        agents = (ROOT / "AGENTS.md").read_text()
        self.assertIn("| Análise de vulnerabilidades (GuardAI) |", agents)
        self.assertIn("skills/vulnerability-analysis/SKILL.md", agents)
        self.assertIn("agent/knowledge/security-basics.md", agents)
        self.assertIn("Especialização GuardAI", (ROOT / "agent/persona.md").read_text())

    def test_skill_frontmatter(self):
        skill = (ROOT / "skills/vulnerability-analysis/SKILL.md").read_text()
        self.assertTrue(skill.startswith("---\nname: vulnerability-analysis\ndescription: "))
        self.assertIn("\n---\n", skill[4:])
        for term in ("autorização", "probabilidade", "impacto", "Severidade", "residual", "indeterminado"):
            self.assertIn(term, skill)

    def test_documented_files(self):
        for name in ("AGENTS.md", "agent/persona.md", "agent/knowledge/security-basics.md",
                     "skills/vulnerability-analysis/SKILL.md", "skills/vulnerability-analysis/README.md",
                     "app.py", "examples/vulnerable/app.py", "docs/hermes-lab.md",
                     "docs/acceptance.md", "docs/analysis.md", "evidence/README.md"):
            with self.subTest(name=name):
                self.assertGreater((ROOT / name).stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
