"""Writes the Google Colab notebooks in notebooks/, one per lesson.

From the repo root (any Python 3.11 or later, and git; no packages needed):

    python tools/build_notebooks.py

The notebooks are generated, not edited by hand. Every file they write and
every command they run comes from tools/steps.py, which is also what
tools/check_outputs.py replays against the lesson pages. Change the steps or
the text there, run this script, then run tools/check_notebooks.py, which
executes every notebook.

Each notebook first builds the package the course starts from, installs it in
editable mode, and replays the commits of the lessons before it, so that the
repository has the same history a student's has. Then it follows the lesson:
`%%writefile` cells stand in for saving a new file, `edit()` cells for
changing a few lines of an existing one, and `!` lines for the terminal. They
are saved without output.

The script runs git itself (in a temporary folder, through tools/replay.py),
because some steps put files back with git, and the next cell has to be
written against what git left there.
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import steps  # noqa: E402
from replay import Replay  # noqa: E402

ROOT = steps.ROOT
OUT = ROOT / "notebooks"

# The versions the lesson pages quote. The pandas is the one Colab ships (see
# RESOURCES.md), so in Colab its pin installs nothing; it is there for runs
# outside Colab, and for the day Colab moves on. Colab's pytest is older than
# the pages' one, so that is the package the first cell really installs.
PANDAS = "2.2.3"
PYTEST = "9.2.0"

PKG = "cleaner"
RUN = f"!cd {PKG} && pytest"
GIT = f"!cd {PKG} && git"

HELPERS = '''
import subprocess
from pathlib import Path


def edit(path, old, new):
    """Replace one piece of a file with another, as you would in an editor."""
    text = Path(path).read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise ValueError(f"expected to find the old text once in {path}, found it {text.count(old)} times")
    Path(path).write_text(text.replace(old, new), encoding="utf-8")
    print(f"edited {path}")


def find_commit(message):
    """The short hash of the newest commit whose message contains these words."""
    found = subprocess.run(
        ["git", "log", "--all", "-1", "--format=%h", "--fixed-strings", "--grep", message],
        cwd="cleaner", capture_output=True, text=True, check=True).stdout.strip()
    if not found:
        raise ValueError(f"no commit has a message containing {message!r}")
    return found
'''

# Used only by the cells that replay earlier lessons.
HISTORY_HELPERS = '''
def _save(path, text):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text, encoding="utf-8")


def _add(path, text):
    old = Path(path).read_text(encoding="utf-8").rstrip("\\n")
    Path(path).write_text(old + "\\n\\n\\n" + text, encoding="utf-8")


def _edit(path, old, new):
    text = Path(path).read_text(encoding="utf-8")
    assert text.count(old) == 1, path
    Path(path).write_text(text.replace(old, new), encoding="utf-8")
'''

QUIET = {"init": "init -q", "commit": "commit -q", "switch": "switch -q", "merge": "merge -q"}


# --- cells ------------------------------------------------------------------

def md(text: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n")}


def code(text: str) -> dict:
    return {"cell_type": "code", "metadata": {}, "execution_count": None,
            "outputs": [], "source": text.strip("\n")}


def write(path: str, content: str) -> dict:
    return code(f"%%writefile {PKG}/{path}\n" + content.strip("\n"))


def add(path: str, content: str) -> dict:
    # Two blank lines first, so the new test is set apart from the one above it.
    return code(f"%%writefile -a {PKG}/{path}\n\n\n" + content.strip("\n"))


def shrink(text: str, old: str, new: str) -> tuple[str, str]:
    """The smallest (old, new) pair that makes the same change to `text`.

    Lines the two versions share at the start and the end are dropped, then put
    back one at a time until the old piece is not empty and appears exactly once.
    """
    a, b = old.split("\n"), new.split("\n")
    head = 0
    while head < min(len(a), len(b)) and a[head] == b[head]:
        head += 1
    tail = 0
    while tail < min(len(a), len(b)) - head and a[len(a) - 1 - tail] == b[len(b) - 1 - tail]:
        tail += 1
    while True:
        small_old = "\n".join(a[head:len(a) - tail])
        small_new = "\n".join(b[head:len(b) - tail])
        if small_old.strip() and text.count(small_old) == 1:
            return small_old, small_new
        if tail > 0:
            tail -= 1
        elif head > 0:
            head -= 1
        else:
            return old, new


def quote(piece: str) -> str:
    if "\n" not in piece and "'" not in piece and "\\" not in piece:
        return f"'{piece}'"
    if "'''" in piece or piece.endswith("'") or "\\" in piece:
        raise SystemExit(f"build_notebooks.py cannot quote {piece[:40]!r}")
    return f"'''{piece}'''"


def edit(path: str, text: str, old: str, new: str) -> dict:
    small_old, small_new = shrink(text, old, new)
    return code(f'edit("{PKG}/{path}",\n     old={quote(small_old)},\n     new={quote(small_new)})')


def git_line(args: str) -> str:
    """A git step as a notebook line. A <<message>> becomes a look-up of its hash."""
    if "{" in args or "}" in args:
        raise SystemExit(f"build_notebooks.py: IPython would expand the braces in {args!r}")
    args = steps.HASH.sub(lambda m: '{find_commit("' + m.group(1) + '")}', args)
    return f"{GIT} {args}"


def intro(n: int) -> dict:
    slug, title = steps.LESSONS[n]
    return md(f"""
# Lesson {n}: {title}

This notebook goes with [Lesson {n} of *{steps.COURSE}*]({steps.SITE}lessons/{slug}.html). The explanations are on that page. The commands and the code are here, ready to run.

- Run the cells from top to bottom, one at a time: click a cell and press Shift+Enter.
- **Before you run a cell that runs git or the tests, say what you expect to see.** That habit is most of the course.
- This is your own copy. Change anything you like; nothing you do here alters the course. To keep your work, choose File, then Save a copy in Drive.
""")


def setup() -> list[dict]:
    return [
        md(f"""
## Set up

Colab already has git, and the pandas the lesson page was written with, version {PANDAS}. Its pytest is older than the page's, so the next cell installs pytest {PYTEST}. It takes a few seconds.
"""),
        code(f'%pip install -q "pandas=={PANDAS}" "pytest=={PYTEST}"'),
        md("Check what you have. A line that starts with `!` goes to the computer's command line, not to Python: it is this notebook's stand-in for the terminal."),
        code("!python --version\n!python -m pytest --version\n"
             "!python -c \"import pandas; print('pandas', pandas.__version__)\"\n!git --version"),
        md(f"""
## How files and commands work here

The lesson has you change files in an editor and type commands in a terminal. A notebook has neither, so three stand-ins do the job.

- **`%%writefile name`** on the first line of a cell saves the rest of the cell as a file, in place of running it. With `-a` it adds the cell to the end of the file; run such a cell once only.
- **`edit(name, old, new)`** changes a few lines of a file that already exists: it finds the `old` text and puts the `new` text in its place. It is defined in the next cell. (You can also open any file from the folder icon at the left edge of Colab and change it by hand.)
- **`!`** at the start of a line sends it to the command line. Every `!` line starts in the notebook's own folder, so the commands below begin with `cd {PKG} &&` to step into the package first.

**What will look different from the lesson page.**

- **Every commit hash, and every date.** A hash is worked out from the files, the author and the time, and yours are your own. Where the page types a hash, a cell here looks yours up with `find_commit()`, also defined in the next cell.
- The page shows output captured on Windows. Colab runs Linux and an older git. So pytest's `platform` line says `linux`, `rootdir:` is `/content/{PKG}`, paths in pytest reports are written with `/` in place of `\\`, timings differ, and one or two of git's hints are worded differently. The results are the same: the counts on pytest's last line, and what git says it did.

The last line of the next cell asks git to show branch names in its logs, as it does in a terminal.
"""),
        code(HELPERS.strip("\n") + "\n\n\n!git config --global log.decorate short"),
    ]


def history_cell(n: int, replay: Replay) -> dict:
    """One cell that makes the file changes and the commits of Lesson n again."""
    lines = [f"# Lesson {n}, replayed. Run it; there is no need to read it."]
    for step in steps.BUILDERS[n]():
        kind = step[0]
        if kind == "write":
            lines.append(f'_save("{PKG}/{step[1]}", {step[2]!r})')
        elif kind == "append":
            lines.append(f'_add("{PKG}/{step[1]}", {step[2]!r})')
        elif kind == "edit":
            lines.append(f'_edit("{PKG}/{step[1]}", {step[2]!r}, {step[3]!r})')
        elif steps.changes_history(step):
            words = step[1].split(" ", 1)
            args = " ".join([QUIET.get(words[0], words[0]), *words[1:]])
            lines.append(git_line(args.replace("branch -d", "branch -q -d")))
        replay.step(step)
    return code("\n".join(lines))


def package_so_far(n: int, replay: Replay) -> list[dict]:
    start = dict(replay.files)
    cells = [
        md(f"""
## The package the course starts from

This is the `cleaner` package as you finished it in Lesson 5 of [Red, Green, Refactor in Python](https://acatlin.github.io/python-red-green-refactor/): seven functions and their 22 tests. The next cells save its files. You do not need to read them now; run each one.
"""),
        code(f'import os\n\nos.makedirs("{PKG}/src/{PKG}", exist_ok=True)\n'
             f'os.makedirs("{PKG}/tests", exist_ok=True)'),
    ]
    cells += [write(name, text) for name, text in start.items()]
    cells += [
        md("""
Install the package in editable mode, with the `dev` group, as in the last two courses. A Colab runtime is already a throwaway environment, so there is no virtual environment to make here.
"""),
        code(f"!cd {PKG} && python -m pip install -q -e . --group dev"),
    ]
    if n > 1:
        earlier = "Lesson 1" if n == 2 else f"Lessons 1 to {n - 1}"
        cells += [
            md(f"""
## The history so far

On your own computer, `cleaner` is by now a git repository with the commits of {earlier} in it. The next cells make the same repository here, by making the same changes and the same commits again, quickly and quietly. The name on the commits is the lesson page's, "{steps.NAME}"; change it in the first of these cells if you like.
"""),
            code(HISTORY_HELPERS),
        ]
        cells += [history_cell(earlier_n, replay) for earlier_n in range(1, n)]
    n_tests = steps.n_tests(replay.files)
    if n == 1:
        cells += [md(f"Run the tests. You should see `{n_tests} passed`."), code(RUN)]
    else:
        cells += [
            md(f"Check where that leaves you: `{n_tests} passed`, a clean working tree, and the history."),
            code(RUN),
            code(f"{GIT} status\n{GIT} log --oneline"),
        ]
    return cells


def lesson_cells(n: int, replay: Replay) -> list[dict]:
    cells = []
    for step in steps.BUILDERS[n]():
        kind = step[0]
        if kind == "md":
            cells.append(md(step[1]))
        elif kind == "write":
            cells.append(write(step[1], step[2]))
        elif kind == "append":
            cells.append(add(step[1], step[2]))
        elif kind == "edit":
            cells.append(edit(step[1], replay.files[step[1]], step[2], step[3]))
        elif kind == "run":
            cells.append(code(f"{RUN} {step[1]}".rstrip()))
        elif kind == "git":
            cells.append(code(git_line(step[1])))
        elif kind == "try":
            cells.append(code(f"# {step[1]}"))
        elif kind == "cell":
            cells.append(code(step[1]))
        elif kind != "clock":
            raise SystemExit(f"build_notebooks.py does not know the step {kind!r}")
        replay.step(step)
    return cells


def outro(n: int) -> dict:
    slug, _ = steps.LESSONS[n]
    text = f"Now go back to the [lesson page]({steps.SITE}lessons/{slug}.html) for the quiz."
    if n < 5:
        text += f" The Lesson {n + 1} notebook starts from the repository as this lesson's guided steps leave it."
    text += """

## On your own computer

A Colab session is thrown away when you close it, and the repository with it. The habit is worth more in a folder that lasts. There, open a terminal in the package folder, activate its virtual environment as in the last two courses, and type the same commands without the `!cd cleaner &&` in front:

```
pytest
git status
git diff
git add .
git commit -m "Say what this commit does"
```
"""
    return md(text)


def cells_for(n: int) -> list[dict]:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        replay = Replay(Path(tmp).resolve(), tests=False)
        return [intro(n), *setup(), *package_so_far(n, replay), *lesson_cells(n, replay), outro(n)]


def notebook_path(n: int) -> Path:
    return OUT / f"{steps.LESSONS[n][0]}.ipynb"


def render(n: int) -> str:
    cells = [{**cell, "source": cell["source"].splitlines(keepends=True)} for cell in cells_for(n)]
    nb = {
        "cells": cells,
        "metadata": {
            "colab": {"provenance": []},
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 4,
    }
    return json.dumps(nb, indent=1, ensure_ascii=False) + "\n"


def main() -> int:
    OUT.mkdir(exist_ok=True)
    for n in steps.LESSONS:
        path = notebook_path(n)
        path.write_text(render(n), encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
