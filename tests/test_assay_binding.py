"""Exercise the binder's public JSON/exit-code contract on disposable sources."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class BindingCLI(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / "tmp" / "assay-binding-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.provider = base / "provider with spaces"
        consumer = base / "consumer" / "game-design"
        self.script = consumer / "scripts" / "bind_assay.py"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / "skills/game-design/scripts/bind_assay.py", self.script)
        self.legacy = self.release_files("0.17.2", b"Selected method\n", b"Conditional reference\n")
        self.current = self.release_files("0.52.0", b"Updated method\n", "Source → claim\n".encode())
        assets = consumer / "assets"
        assets.mkdir()
        self.write_binding(assets / "assay-binding.json", "0.17.2", self.legacy)
        self.write_binding(assets / "assay-binding-0.52.0.json", "0.52.0", self.current)
        self.write_provider(self.legacy)

    def release_files(self, version, method, reference):
        return {
            "VERSION": f"{version}\n".encode(),
            "catalog.toml": f'label = "{version}"\n'.encode(),
            "LICENSE": b"Synthetic test fixture\n",
            "skills/evidence-research/SKILL.md": method,
            "skills/evidence-research/references/claims.md": reference,
        }

    def write_binding(self, target, version, files):
        hashes = {path: hashlib.sha256(content).hexdigest() for path, content in files.items()}
        binding = {
            "assay": {"commit": "fixture", "version": version},
            "identity_files": {path: digest for path, digest in hashes.items() if not path.startswith("skills/")},
            "owners": {
                "evidence-research": {path: digest for path, digest in hashes.items() if path.startswith("skills/")},
                "unused-owner": {"skills/unused-owner/SKILL.md": hashlib.sha256(b"Unused method\n").hexdigest()},
            },
        }
        target.write_text(json.dumps(binding), encoding="utf-8")

    def write_provider(self, files):
        for relative, content in files.items():
            path = self.provider / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)

    def run_cli(self, code, status, reason, *, state="enabled", method="evidence-research", resource="SKILL.md"):
        result = subprocess.run(
            [sys.executable, "-B", str(self.script), "--assay-root", str(self.provider),
             "--provider-state", state, "--method", method, "--resource", resource, "--read"],
            cwd=self.temp.name, capture_output=True, text=True, encoding="utf-8", check=False,
            env={**os.environ, "PYTHONIOENCODING": "cp1251"},
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        self.assertEqual(result.stderr, "", result.stderr)
        output = json.loads(result.stdout)
        self.assertEqual((output["status"], output["reason"]), (status, reason))
        return output

    def test_valid_changed_missing_disabled_and_missing_owner_keep_distinct_results(self):
        output = self.run_cli(0, "verified", "matched_owner_bytes")
        self.assertEqual(output["assay"]["version"], "0.17.2")
        self.assertEqual(output["content"], "Selected method\n")
        self.assertEqual(output["checked_files"], 5)
        self.assertFalse(output["permission_attestation"])
        reference = self.provider / "skills/evidence-research/references/claims.md"
        reference.write_text("Changed reference\n", encoding="utf-8")
        self.run_cli(1, "incompatible", "resource_changed")
        reference.unlink()
        self.run_cli(2, "unavailable", "resource_unreadable")
        self.run_cli(2, "unavailable", "provider_disabled", state="disabled")
        self.run_cli(2, "unavailable", "missing_required_peer", method="unused-owner")

    def test_selects_current_release_and_rejects_mixed_release_resources(self):
        self.write_provider(self.current)
        resource = "references/claims.md"
        output = self.run_cli(0, "verified", "matched_owner_bytes", resource=resource)
        self.assertEqual(output["assay"]["version"], "0.52.0")
        self.assertEqual(output["content"], "Source → claim\n")
        reference = f"skills/evidence-research/{resource}"
        self.write_provider({reference: self.legacy[reference]})
        output = self.run_cli(1, "incompatible", "resource_changed")
        self.assertEqual(output["detail"], reference)
        self.assertNotIn("content", output)
        (self.provider / reference).unlink()
        self.run_cli(2, "unavailable", "resource_unreadable", resource=resource)

    def test_rejects_label_only_upgrade_and_unsupported_or_missing_version(self):
        version_file = self.provider / "VERSION"
        version_file.write_bytes(self.current["VERSION"])
        output = self.run_cli(1, "incompatible", "resource_changed")
        self.assertEqual(output["detail"], "catalog.toml")
        version_file.write_bytes(b"9.9.9\n")
        output = self.run_cli(1, "incompatible", "resource_changed")
        self.assertEqual(output["detail"], "VERSION")
        version_file.unlink()
        self.run_cli(2, "unavailable", "resource_unreadable")

    def test_cyclic_required_resource_is_unavailable_json_without_traceback(self):
        resource = self.provider / "skills/evidence-research/SKILL.md"
        resource.unlink()
        try:
            resource.symlink_to(resource.name)
        except OSError as exc:
            self.skipTest(f"Cannot create the symlink fixture on this platform: {exc}")
        self.run_cli(2, "unavailable", "resource_unreadable")


if __name__ == "__main__":
    unittest.main()
