"""Replays the steps of tools/steps.py with a real git and a real pytest.

Used by check_outputs.py (everything, to compare with the pages) and by
build_notebooks.py and check_notebooks.py (the file changes and the commits
only, to learn what the package holds when a lesson begins).

The replay is arranged so that it prints the same thing on any computer:

  * git reads no configuration but its own: the system file is switched off
    and the "global" file is an empty one in the temporary folder, which the
    lesson's own `git config --global` commands then fill in,
  * every commit carries a date set by the ("clock", ...) steps, so the commit
    hashes are the same on every run and can be quoted on the pages,
  * `log.decorate` is on, as it is in a terminal, so `git log` shows the branch
    names in brackets.
"""
from __future__ import annotations

import functools
import os
import shlex
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import steps  # noqa: E402

YOU = "C:\\Users\\you"
STEP = timedelta(minutes=6)


class Replay:
    def __init__(self, tmp: Path, tests: bool = True) -> None:
        self.tmp = tmp
        self.package = tmp / "cleaner"
        self.tests = tests
        self.files = steps.start_files()
        self.hashes: dict[str, str] = {}
        self.clock = datetime(2026, 11, 30, 10, 0)
        config = tmp / "gitconfig"
        config.write_text("", encoding="utf-8")
        self.env = {
            **{k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
            "GIT_CONFIG_GLOBAL": str(config),
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_COUNT": "2",
            "GIT_CONFIG_KEY_0": "log.decorate", "GIT_CONFIG_VALUE_0": "short",
            "GIT_CONFIG_KEY_1": "core.autocrlf", "GIT_CONFIG_VALUE_1": "false",
            "GIT_PAGER": "cat", "GIT_TERMINAL_PROMPT": "0", "TZ": "UTC",
            "COLUMNS": "80", "NO_COLOR": "1", "PYTHONUTF8": "1",
            "PYTHONPATH": str(self.package / "src"),
            # `git bisect run pytest` must find the pytest of this environment.
            "PATH": str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"],
        }
        self.write()

    # --- files ---------------------------------------------------------------

    def write(self, only: str | None = None) -> None:
        for name, content in self.files.items():
            if only is None or name == only:
                path = self.package / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")

    def reload(self) -> None:
        """After git has changed the folder, read back what is there."""
        self.files = {}
        for name in steps.FILES:
            path = self.package / name
            if path.exists():
                self.files[name] = path.read_bytes().decode("utf-8")

    # --- commands ------------------------------------------------------------

    def _run(self, argv: list[str]) -> str:
        result = subprocess.run(argv, cwd=self.package, env=self.env, capture_output=True,
                                text=True, encoding="utf-8", errors="replace")
        text = result.stdout + result.stderr
        return text.replace(str(self.tmp), YOU).replace(self.tmp.as_posix(), YOU.replace("\\", "/"))

    def pytest(self, args: str) -> str:
        return self._run([sys.executable, "-m", "pytest", *args.split()])

    def git(self, args: str) -> str:
        args = steps.HASH.sub(lambda m: self.hashes[m.group(1)], args)
        words = shlex.split(args)
        makes_commit = words[0] in {"commit", "revert"}
        if makes_commit:
            stamp = self.clock.strftime("%Y-%m-%dT%H:%M:%S +0000")
            self.env["GIT_AUTHOR_DATE"] = self.env["GIT_COMMITTER_DATE"] = stamp
            self.clock += STEP
        text = self._run(["git", *words])
        if makes_commit:
            subject = self._run(["git", "log", "-1", "--format=%s"]).strip()
            self.hashes[subject] = self._run(["git", "rev-parse", "--short", "HEAD"]).strip()
        return text

    def shown(self, args: str) -> str:
        """The command as a student types it, with real hashes."""
        return steps.HASH.sub(lambda m: self.hashes[m.group(1)], args)

    def step(self, step: tuple) -> str | None:
        """Carries out one step. Returns what it printed, for a run or a git step."""
        kind = step[0]
        if kind == "clock":
            self.clock = datetime.fromisoformat(step[1])
        elif kind in {"write", "append", "edit"}:
            self.write(only=steps.apply(self.files, step))
        elif kind == "run" and self.tests:
            return self.pytest(step[1])
        elif kind == "git" and (self.tests or steps.changes_history(step)):
            text = self.git(step[1])
            self.reload()
            return text
        return None


@functools.lru_cache(maxsize=None)
def _before(n: int) -> tuple[tuple[tuple[str, str], ...], tuple[str, ...]]:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        replay = Replay(Path(tmp).resolve(), tests=False)
        for earlier in range(1, n):
            for step in steps.BUILDERS[earlier]():
                replay.step(step)
        subjects = replay.git("log --format=%s").splitlines() if n > 1 else []
        return tuple(replay.files.items()), tuple(subjects)


def files_before(n: int) -> dict[str, str]:
    """The package as it stands when Lesson n begins (needs git, not pytest)."""
    return dict(_before(n)[0])


def files_after(n: int) -> dict[str, str]:
    return files_before(n + 1)


def subjects_after(n: int) -> list[str]:
    """The messages of the commits a student has after Lesson n, newest first."""
    return list(_before(n + 1)[1])
