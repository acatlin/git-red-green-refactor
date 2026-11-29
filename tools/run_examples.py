"""Runs the tests of both example packages so the code in the lessons stays correct.

From the repo root, in an environment with pandas and pytest:

    python tools/run_examples.py

examples/cleaner-start is the package the course begins with (22 tests) and
examples/cleaner is the package after Lesson 5 (28 tests). Both are called
`cleaner`, so they cannot both be installed in one environment. This script
therefore runs each with its own src/ folder on PYTHONPATH, which takes
priority over any installed copy. To check an example the way a student uses
it, install it as its README says and run plain `pytest` in its folder.

Warnings that no test asked for are treated as errors (`-W error`).
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"

# (folder, number of tests the lessons say it has)
PACKAGES = [("cleaner-start", 22), ("cleaner", 28)]


def run_pytest(folder: Path, expected_tests: int) -> bool:
    print(f"\n== {folder.relative_to(ROOT).as_posix()}", flush=True)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-W", "error", "-q", "-p", "no:cacheprovider"],
        cwd=folder,
        env={**os.environ, "PYTHONPATH": str(folder / "src")},
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    print(result.stdout.rstrip())
    if result.stderr.strip():
        print(result.stderr.rstrip())
    if result.returncode != 0:
        print(f"FAILED: pytest exited with code {result.returncode}")
        return False
    if f"{expected_tests} passed" not in result.stdout:
        print(f"FAILED: expected exactly {expected_tests} tests to pass")
        return False
    return True


def main() -> int:
    ok = True
    for name, n_tests in PACKAGES:
        ok = run_pytest(EXAMPLES / name, n_tests) and ok
    print("\nAll example tests passed." if ok else "\nSome example checks failed.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
