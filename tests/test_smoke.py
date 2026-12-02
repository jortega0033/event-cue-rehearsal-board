import importlib
import subprocess
import sys
import unittest

MODULES = ["contracts", "store", "drafts", "reducer", "commands", "server", "cli"]


def run(*args):
    return subprocess.run([sys.executable, "-m", "cue_board", *args], capture_output=True, text=True)


class Smoke(unittest.TestCase):
    def test_modules_import(self):
        for m in MODULES:
            importlib.import_module(f"cue_board.{m}")

    def test_help_and_version(self):
        self.assertEqual(run("--help").returncode, 0)
        r = run("--version")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "cue_board 0.0.0"))

    def test_stub_exits_non_zero(self):
        r = run("preflight")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("not implemented yet: see #2", r.stderr)
