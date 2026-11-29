# cleaner (after Lesson 5)

The `cleaner` package as it stands at the end of [Commit on Green](https://acatlin.github.io/git-red-green-refactor/), after the guided steps of all five lessons. Compare it with [`cleaner-start`](../cleaner-start), where the course begins.

What the course really produces is a history, and a folder inside another repository cannot carry one. [`HISTORY.txt`](HISTORY.txt) is that history: the output of `git log --oneline` at the end of Lesson 5, newest commit first.

| Lesson | Commits | What they did |
|---|---|---|
| 1 | 1 | The baseline: the 22 passing tests of the last course, and a `.gitignore` |
| 2 | 3 | `only_digits()` in two turns of the cycle (two tests), and one refactoring |
| 3 | 2 | Two refactorings in `clean.py`, made in small steps after a larger attempt was thrown away with `git restore` |
| 4 | 3 | `surname_first()` (three tests), built on a branch and merged into `main` |
| 5 | 6 | Four tidy-ups, one of which broke `summarise_by()` for missing values; the revert of that one, found with `git bisect`; and the test that now guards the behaviour, in `tests/test_summarise.py` |

The Python files, `.gitignore`, `pyproject.toml` and `HISTORY.txt` here are produced by replaying the lessons (`python tools/check_outputs.py --write-example` in the repository root), so do not edit them by hand. The hashes in `HISTORY.txt` are those on the lesson pages; a student's own differ.

To run the tests, copy the folder to somewhere of your own, open a terminal in it and make a virtual environment.

On Windows:

```
python -m venv .venv
.venv\Scripts\activate
```

On macOS and Linux:

```sh
python3 -m venv .venv
source .venv/bin/activate
```

Then, on any system:

```sh
python -m pip install -e . --group dev
pytest
```

You should see `28 passed`.
