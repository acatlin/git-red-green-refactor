"""Executes the Colab notebooks in notebooks/ so they cannot rot.

From the repo root, in an environment with nbclient and ipykernel, and with git:

    python -m pip install nbclient ipykernel
    python tools/check_notebooks.py          # all five
    python tools/check_notebooks.py 2 4      # only these lessons

For each notebook it checks that:
  * the file is what tools/build_notebooks.py writes, and holds no output,
  * every cell runs without raising,
  * the results the lesson promises appear, in order (`1 failed, 22 passed`,
    `nothing to commit, working tree clean`, `is the first bad commit`, and so
    on; the list comes from tools/steps.py),
  * the files the notebook leaves behind, and the commits in its repository,
    are the ones the lesson's steps produce (for Lesson 5, the files in
    examples/cleaner and the history in examples/cleaner/HISTORY.txt).

Each notebook runs in a temporary folder. Its first cell pins the pandas and
pytest versions the pages quote (in Colab that pandas is already there, so
only pytest is installed). pandas 2.2.3 has no build for Python 3.14, so run
this with Python 3.13 or older.

The notebooks run `git config --global`. So that this does not touch your own
git settings, the check points git at a configuration file in the temporary
folder (GIT_CONFIG_GLOBAL) and switches the system-wide file off.

Every notebook installs its own copy of the `cleaner` package, in editable
mode, into the environment this script runs in. Those copies are deleted with
the temporary folders, so the script uninstalls `cleaner` when it has finished.
If one of the examples was installed there before, it is installed again.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_notebooks as build  # noqa: E402
import replay  # noqa: E402
import steps  # noqa: E402

ROOT = steps.ROOT
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def expected(n: int) -> list[list[str]]:
    """What the notebook must print: one group of strings for each command, in order."""
    wanted = [[f"{steps.n_tests(replay.files_before(n))} passed"]]
    for step in steps.BUILDERS[n]():
        if step[0] in {"run", "git"} and step[2]:
            wanted.append(step[2])
    return wanted


def output_text(nb) -> str:
    parts = []
    for cell in nb.cells:
        for out in cell.get("outputs", []):
            if out.output_type == "stream":
                parts.append(out.text)
            elif out.output_type == "error":
                parts.append(f"{out.ename}: {out.evalue}")
            elif "text/plain" in out.get("data", {}):
                parts.append(out.data["text/plain"])
    # In a notebook on Linux a `!` command runs in a terminal, so git colours
    # its output. Take the colour codes out before looking for anything.
    return ANSI.sub("", "\n".join(parts))


def same(name: str, got: str, want: str) -> bool:
    if name.endswith(".py"):
        return ast.dump(ast.parse(got)) == ast.dump(ast.parse(want))
    return got.strip() == want.strip()


def compare_files(n: int, work: Path) -> list[str]:
    problems = []
    for name, want in replay.files_after(n).items():
        path = work / build.PKG / name
        if not path.exists():
            problems.append(f"the notebook did not write {name}")
        elif not same(name, path.read_text(encoding="utf-8"), want):
            problems.append(f"{name} is not what the steps of Lesson {n} produce")
    return problems


def compare_history(n: int, work: Path) -> list[str]:
    got = subprocess.run(["git", "log", "--format=%s"], cwd=work / build.PKG,
                         capture_output=True, text=True, encoding="utf-8").stdout.splitlines()
    want = replay.subjects_after(n)
    if got != want:
        return [f"the notebook's repository has the commits {got}, and the steps of "
                f"Lesson {n} leave {want}"]
    return []


def check(n: int) -> list[str]:
    import nbformat
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError

    path = build.notebook_path(n)
    rel = path.relative_to(ROOT).as_posix()
    if not path.exists():
        return [f"{rel} is missing: run python tools/build_notebooks.py"]
    saved = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
    if saved != build.render(n):
        return [f"{rel} is not what tools/build_notebooks.py writes: run it again"]
    if any(c.get("outputs") for c in json.loads(saved)["cells"]):
        return [f"{rel} was saved with output"]

    nb = nbformat.reads(saved, as_version=4)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        work = Path(tmp).resolve()
        config = work / "gitconfig"
        config.write_text("", encoding="utf-8")
        os.environ["GIT_CONFIG_GLOBAL"] = str(config)
        client = NotebookClient(nb, timeout=900, kernel_name="python3",
                                resources={"metadata": {"path": str(work)}})
        try:
            client.execute()
        except CellExecutionError as err:
            return [f"{rel}: a cell failed that should not have:\n{err}"]
        problems = compare_files(n, work) + compare_history(n, work)

    text = output_text(nb)
    pos = 0
    for group in expected(n):
        end = pos
        for want in group:
            found = text.find(want, pos)
            if found < 0:
                where = "at all" if want not in text else "in the expected place"
                problems.append(f"{rel}: did not print {want!r} {where}")
            else:
                end = max(end, found + len(want))
        pos = end
    if problems and os.environ.get("NOTEBOOK_DEBUG"):
        print(text)
    return problems


def installed_example() -> Path | None:
    """The examples/ folder `cleaner` is installed from, if it is one of ours."""
    spec = importlib.util.find_spec("cleaner")
    if spec is None or spec.origin is None:
        return None
    for folder in (steps.FINISHED, steps.START):
        if folder in Path(spec.origin).parents:
            return folder
    return None


def main(argv: list[str]) -> int:
    if importlib.util.find_spec("nbclient") is None or importlib.util.find_spec("ipykernel") is None:
        print("FAILED: this check needs nbclient and ipykernel. Run:\n"
              "  python -m pip install nbclient ipykernel")
        return 1

    # `!python` and `!pytest` in the notebooks must be the ones of this environment.
    os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]
    os.environ.update(COLUMNS="80", NO_COLOR="1", PYTHONUTF8="1", PIP_DISABLE_PIP_VERSION_CHECK="1",
                      GIT_CONFIG_NOSYSTEM="1", GIT_PAGER="cat", GIT_EDITOR="true",
                      GIT_TERMINAL_PROMPT="0")

    lessons = [int(a) for a in argv] or list(steps.LESSONS)
    restore = installed_example()

    problems = 0
    try:
        for n in lessons:
            found = check(n)
            name = build.notebook_path(n).name
            print(f"{name}: {'OK' if not found else 'FAILED'}", flush=True)
            for p in found:
                print(f"  {p}")
            problems += len(found)
    finally:
        os.environ.pop("GIT_CONFIG_GLOBAL", None)
        subprocess.run([sys.executable, "-m", "pip", "uninstall", "-q", "-y", "cleaner"], check=False)
        if restore is not None:
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--no-deps", "-e",
                            str(restore)], check=True)
            print(f"Reinstalled {restore.relative_to(ROOT).as_posix()} in editable mode.")

    print(f"Checked {len(lessons)} notebook(s): "
          f"{'OK' if not problems else str(problems) + ' problem(s)'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
