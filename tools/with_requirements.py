"""Run a check with the packages requirements-dev.txt pins, whatever Python calls it.

Release Kit starts the configured checks with the first Python on PATH, which need not
carry this repository's packages. This entry point keeps an environment of its own in
the ignored .cache/tools-env, builds it from the Python that runs it when
requirements-dev.txt changes, and runs its arguments there.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ENVIRONMENT = ROOT / ".cache" / "tools-env"
REQUIREMENTS = ROOT / "requirements-dev.txt"
STAMP = "requirements.sha256"


def interpreter(environment: Path) -> Path:
    return environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def refuse(reason: str) -> SystemExit:
    return SystemExit(f"with_requirements: {reason}; remove it yourself")


def prepare(environment: Path, requirements: Path) -> Path:
    """The Python of an environment that holds exactly these requirements."""
    digest = hashlib.sha256(requirements.read_bytes()).hexdigest()
    stamp = environment / STAMP
    python = interpreter(environment)
    if python.is_file() and stamp.is_file() and stamp.read_text("utf-8") == digest:
        return python
    if environment.exists():
        # A rebuild deletes the environment, so its path may not lead elsewhere.
        if environment.resolve() != environment:
            raise refuse(f"{environment} is reached through a link")
        if not stamp.is_file():
            raise refuse(f"{environment} was not built by this script")
        shutil.rmtree(environment)
    subprocess.run([sys.executable, "-m", "venv", str(environment)], check=True)
    # An interrupted build stays recognisable as this script's and is not current.
    stamp.write_text("building", "utf-8")
    subprocess.run([str(python), "-m", "pip", "install", "--disable-pip-version-check", "--quiet",
                    "--only-binary", ":all:", "-r", str(requirements)], check=True)
    stamp.write_text(digest, "utf-8")
    return python


if __name__ == "__main__":
    if not sys.argv[1:]:
        raise SystemExit("usage: with_requirements.py PYTHON_ARGUMENTS...")
    raise SystemExit(subprocess.run([str(prepare(ENVIRONMENT, REQUIREMENTS)), "-B", *sys.argv[1:]],
                                    cwd=ROOT, check=False).returncode)
