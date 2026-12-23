"""The release checks bring their own packages and never delete a foreign directory."""
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

SOURCE = Path(__file__).resolve().parents[1] / "tools/with_requirements.py"
SPEC = importlib.util.spec_from_file_location("with_requirements", SOURCE)
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)


class EnvironmentTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        # Comments alone install nothing, so the test needs no network.
        self.requirements = self.root / "requirements.txt"
        self.requirements.write_text("# first\n", "utf-8")
        self.environment = self.root / "env"

    def test_an_environment_is_built_once_per_requirements(self):
        with mock.patch.object(tool.subprocess, "run", wraps=subprocess.run) as run:
            python = tool.prepare(self.environment, self.requirements)
            built = run.call_count
            self.assertEqual(tool.prepare(self.environment, self.requirements), python)
            self.assertEqual(run.call_count, built)
            self.requirements.write_text("# second\n", "utf-8")
            tool.prepare(self.environment, self.requirements)
            self.assertEqual(run.call_count, 2 * built)
        prefix = subprocess.run([python, "-c", "import sys; print(sys.prefix)"],
                                capture_output=True, text=True, check=True)
        self.assertEqual(Path(prefix.stdout.strip()).resolve(), self.environment)
        self.assertEqual((self.environment / tool.STAMP).read_text("utf-8"),
                         hashlib.sha256(self.requirements.read_bytes()).hexdigest())

    def test_an_interrupted_build_is_rebuilt(self):
        with mock.patch.object(tool.subprocess, "run", side_effect=[mock.DEFAULT, subprocess.CalledProcessError(1, "pip")],
                               return_value=None):
            self.environment.mkdir()
            (self.environment / tool.STAMP).write_text("building", "utf-8")
            with mock.patch.object(tool.shutil, "rmtree") as removed, self.assertRaises(subprocess.CalledProcessError):
                tool.prepare(self.environment, self.requirements)
        removed.assert_called_once_with(self.environment)
        self.assertEqual((self.environment / tool.STAMP).read_text("utf-8"), "building")

    def test_a_directory_it_did_not_build_is_kept(self):
        self.environment.mkdir()
        (self.environment / "notes.txt").write_text("mine", "utf-8")
        with self.assertRaisesRegex(SystemExit, "not built by this script"):
            tool.prepare(self.environment, self.requirements)
        self.assertEqual((self.environment / "notes.txt").read_text("utf-8"), "mine")


if __name__ == "__main__":
    unittest.main()
