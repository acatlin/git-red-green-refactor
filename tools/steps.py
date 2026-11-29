"""The steps of every lesson, in the order a student takes them.

This file is the single description of what happens in the course. Three
tools read it:

  * tools/check_outputs.py replays the steps in a temporary copy of the
    package and checks the output shown on the lesson pages against the result,
  * tools/build_notebooks.py turns the steps into the Colab notebooks,
  * tools/check_notebooks.py runs those notebooks.

A lesson is a list of steps. Each step is a tuple:

  ("md", text)                    prose for the notebook (ignored by the replay)
  ("write", path, content)        create a file, or replace all of it
  ("append", path, content)       add a test to the end of a test file
  ("edit", path, old, new)        change part of a file
  ("cell", code)                  a ready-made notebook cell that changes no file
                                  (ignored by the replay)
  ("run", args, [expected, ...])  run pytest with these arguments; every
                                  expected string must appear in what it prints
  ("git", args, [expected, ...])  run git with these arguments, the same way
  ("clock", "2026-12-01T10:00")   the date the next commits carry in the replay
                                  (ignored by the notebooks)
  ("try", hint)                   an empty notebook cell for the student

In a git step, <<some commit message>> stands for the short hash of the commit
with that message. The replay looks the hash up; a notebook asks git for it.

Paths are relative to the package folder, cleaner/. The package the course
starts from is examples/cleaner-start; replaying all five lessons must end
with exactly the files in examples/cleaner.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
START = EXAMPLES / "cleaner-start"
FINISHED = EXAMPLES / "cleaner"

SITE = "https://acatlin.github.io/git-red-green-refactor/"
REPO = "https://github.com/acatlin/git-red-green-refactor"
COURSE = "Commit on Green"

LESSONS = {
    1: ("0001-a-green-baseline", "A green baseline"),
    2: ("0002-commit-on-green", "Commit on green"),
    3: ("0003-back-to-green", "Back to green"),
    4: ("0004-a-branch-for-a-feature", "A branch for a feature"),
    5: ("0005-find-the-commit-that-broke-it", "Find the commit that broke it"),
}

IGNORE = ".gitignore"
CLEAN = "src/cleaner/clean.py"
TEXT = "src/cleaner/text.py"
T_CLEAN = "tests/test_clean.py"
T_TEXT = "tests/test_text.py"
T_SUMMARISE = "tests/test_summarise.py"

# The files of the package, in the order the notebooks write them.
FILES = [IGNORE, "pyproject.toml", "src/cleaner/__init__.py", CLEAN, TEXT,
         T_CLEAN, T_TEXT, T_SUMMARISE]

# The name and address the pages show. A student types their own.
NAME = "Your Name"
EMAIL = "you@example.com"

HASH = re.compile(r"<<(.+?)>>")


# --- Lesson 1: the first commit ----------------------------------------------

GITIGNORE = """# Files that Python and pytest make, and can make again
__pycache__/
.pytest_cache/
.venv/
"""

M_BASELINE = "Start from a green run: 22 tests pass"


def lesson_1() -> list[tuple]:
    return [
        ("clock", "2026-11-30T10:00"),
        ("md", """
## Is git there, and does it know who you are?

Git signs every commit with a name and an email address. Change the two lines below to your own before you run them. `--global` means "for every project on this computer"; in Colab that is this one session.
"""),
        ("git", "--version", ["git version"]),
        ("git", f'config --global user.name "{NAME}"', []),
        ("git", f"config --global user.email {EMAIL}", []),
        ("md", """
## Start on green

A baseline is only worth having if it works. Run the tests first.
"""),
        ("run", "", ["22 passed"]),
        ("md", """
## Make the folder a repository

`git init` creates a hidden folder, `.git`, inside `cleaner`. That folder is the repository: everything git remembers will live there. `-b main` names the first branch `main`.
"""),
        ("git", "init -b main", ["Initialized empty Git repository"]),
        ("md", "Ask git what it sees. Nothing is recorded yet, so every file is *untracked*."),
        ("git", "status", ["No commits yet", "Untracked files", "src/", "tests/"]),
        ("md", """
## Say what git should never record

Running the tests left `__pycache__` folders inside `src/` and `tests/`. Python makes them again whenever it needs them, so they do not belong in the history. A file called `.gitignore` lists what git should leave alone.
"""),
        ("write", IGNORE, GITIGNORE),
        ("git", "status", ["Untracked files", ".gitignore"]),
        ("md", """
## Stage, check, commit

`git add .` puts every file that is not ignored into the *staging area*: the list of what the next commit will hold. `git status` then shows that list. Read it before you commit: there should be seven files, and none with `__pycache__` in its name.
"""),
        ("git", "add .", []),
        ("git", "status", ["Changes to be committed", "new file:   src/cleaner/clean.py"]),
        ("md", "Seven files, all yours. Record them, with a message that says what state this is."),
        ("git", f'commit -m "{M_BASELINE}"', ["root-commit", "7 files changed"]),
        ("git", "status", ["nothing to commit, working tree clean"]),
        ("git", "log", [M_BASELINE, f"Author: {NAME} <{EMAIL}>"]),
        ("md", """
That is a commit: a snapshot of the seven files, with your name, the date and your message. The long string of letters and digits is its name. Yours will differ from the one on the lesson page, because your name and the time are part of what it is made from.

## Try it

Steps 1 and 2 of the lesson are what you have just done.

3. Ask git what it is ignoring: run the next cell and find the `__pycache__` folders in what it prints.
"""),
        ("cell", "!cd cleaner && git status --ignored"),
        ("md", """
4. A change of your own. Save a file `README.md` in `cleaner` (a `%%writefile cleaner/README.md` cell) with two lines saying what the package is for. Run `git status` and predict what it will say before you do. Then stage the file, commit it with a message of your own, and run `git log --oneline`.
"""),
        ("try", "step 4: your README (start the cell with %%writefile cleaner/README.md)"),
        ("try", "step 4: !cd cleaner && git status   ...then add, commit and log"),
    ]


# --- Lesson 2: only_digits(), one commit per green ----------------------------

TEXT_IMPORT_0 = "from cleaner.text import squish\n"
TEXT_IMPORT_1 = "from cleaner.text import only_digits, squish\n"

DIGITS_TEST_1 = '''def test_only_digits_removes_spaces():
    assert only_digits("555 0100") == "5550100"
'''
DIGITS_TEST_2 = '''def test_only_digits_removes_brackets_and_hyphens():
    assert only_digits("(212) 555-0100") == "2125550100"
'''

DIGITS_HEAD = '''def only_digits(text):
    """Keep the digits of a string and drop every other character."""
'''
DIGITS_STUB = DIGITS_HEAD
DIGITS_1 = DIGITS_HEAD + '''    return text.replace(" ", "")
'''
DIGITS_2 = DIGITS_HEAD + '''    digits = ""
    for c in text:
        if c.isdigit():
            digits = digits + c
    return digits
'''
DIGITS_3 = DIGITS_HEAD + '''    digits = ""
    for character in text:
        if character.isdigit():
            digits = digits + character
    return digits
'''

M_DIGITS_1 = "Add only_digits(): remove spaces"
M_DIGITS_2 = "only_digits(): drop everything that is not a digit"
M_DIGITS_3 = "Refactor: spell out character in only_digits()"


def lesson_2() -> list[tuple]:
    return [
        ("clock", "2026-12-01T10:00"),
        ("md", """
## Start on green, and clean

Two checks before any work: the tests pass, and git has nothing waiting to be committed.
"""),
        ("run", "", ["22 passed"]),
        ("git", "status", ["nothing to commit, working tree clean"]),
        ("md", """
## First turn

**Red.** A new function, `only_digits()`, for telephone numbers typed in different ways. The test first: the import line of the test file gains the name (first cell), and the test goes at the end (second cell). Then the function with no body, so that the test can run and fail for the right reason.
"""),
        ("edit", T_TEXT, TEXT_IMPORT_0, TEXT_IMPORT_1),
        ("append", T_TEXT, DIGITS_TEST_1),
        ("append", TEXT, DIGITS_STUB),
        ("run", "", ["assert None == '5550100'", "1 failed, 22 passed"]),
        ("md", "Red, and the right red. Ask git what has happened since the last commit. Say what you expect first."),
        ("git", "status", ["modified:   src/cleaner/text.py", "modified:   tests/test_text.py"]),
        ("md", """
Two files changed, and the tests fail. **Do not commit now.** A commit is a place you may want to come back to, and nobody wants to come back to red.

**Green.** The least code that passes.
"""),
        ("edit", TEXT, DIGITS_STUB, DIGITS_1),
        ("run", "", ["23 passed"]),
        ("md", """
Green. Before you record it, read what you are about to record. `git diff` shows every line that differs from the last commit: `-` for a line taken out, `+` for a line put in.
"""),
        ("git", "diff", ["+def only_digits(text):", "+def test_only_digits_removes_spaces():"]),
        ("md", "That is one test and the code that passes it, and nothing else. Stage it and commit it."),
        ("git", "add .", []),
        ("git", f'commit -m "{M_DIGITS_1}"', ["2 files changed"]),
        ("md", """
**Refactor?** One line. Nothing to tidy.

## Second turn

**Red.**
"""),
        ("append", T_TEXT, DIGITS_TEST_2),
        ("run", "", ["assert '(212)555-0100' == '2125550100'", "1 failed, 23 passed"]),
        ("md", "**Green.** Removing spaces is not enough. Keep the characters that are digits."),
        ("edit", TEXT, DIGITS_1, DIGITS_2),
        ("run", "", ["24 passed"]),
        ("git", "diff", ['-    return text.replace(" ", "")', "+        if c.isdigit():"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_DIGITS_2}"', ["2 files changed"]),
        ("md", """
**Refactor.** The look finds something small this time: `c` could say what it is. This changes structure and no behaviour, so no test is edited, and it gets a commit of its own.
"""),
        ("edit", TEXT, DIGITS_2, DIGITS_3),
        ("run", "", ["24 passed"]),
        ("git", "diff", ["-    for c in text:", "+    for character in text:"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_DIGITS_3}"', ["1 file changed, 3 insertions(+), 3 deletions(-)"]),
        ("md", """
## The history so far

One line per commit, newest first.
"""),
        ("git", "log --oneline", [M_DIGITS_3, M_DIGITS_2, M_DIGITS_1, M_BASELINE]),
        ("md", """
Every line is a state in which all the tests passed. Two commits changed behaviour, and each holds a test and the code for it. One changed structure, and says so.

## Try it

Steps 1 and 2 of the lesson are what you have just done.

3. A third turn of your own, with its commit: a missing value. `only_digits(None)` should return `None`. Red first (predict the message), then green, then `git diff`, then commit.
"""),
        ("try", "step 3: your test (start the cell with %%writefile -a cleaner/tests/test_text.py)"),
        ("run", "", []),
        ("try", "step 3: the code, then !cd cleaner && pytest, then git diff, add and commit"),
        ("md", """
4. A refactoring of your own, in a commit of its own: rename `digits` inside `only_digits()` to a name you prefer. Run the tests, read `git diff`, and commit with a message that starts `Refactor:`. Then run `git log --oneline` and read your history from the bottom up.
"""),
        ("try", "step 4"),
    ]


# --- Lesson 3: git restore ----------------------------------------------------

SQUISH_OK = '    return " ".join(text.split())\n'
SQUISH_MISTAKE = "    return text.strip()\n"

RESCALE_OLD = '''    lo, hi = x.min(), x.max()
    if lo == hi:
        return x * 0.0 + 0.5  # every value is the same: all 0.5, missing kept
    return (x - lo) / (hi - lo)
'''
RESCALE_NEW = '''    low, high = x.min(), x.max()
    if low == high:
        return x * 0.0 + 0.5  # every value is the same: all 0.5, missing kept
    return (x - low) / (high - low)
'''

SNAKE_OLD = '''    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
'''
SNAKE_SLIP = '''    name = name.lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name
'''
SNAKE_NEW = '''    name = name.lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")
'''

LOOP_OLD = '''        n = bases.count(base)
        cleaned.append(base if n == 1 else f"{base}_{n}")
'''
LOOP_NEW = '''        n = bases.count(base)
        if n > 1:
            base = f"{base}_{n}"
        cleaned.append(base)
'''

M_RESCALE = "Refactor: spell out low and high in rescale01()"
M_SNAKE = "Refactor: one step per line in _snake()"


def lesson_3() -> list[tuple]:
    return [
        ("clock", "2026-12-02T10:00"),
        ("run", "", ["24 passed"]),
        ("git", "status", ["nothing to commit, working tree clean"]),
        ("md", """
## A deliberate mistake, undone by git

In the last course you checked that a test can fail by breaking the code on purpose, and then you put the code back by hand. Now git can put it back, and tell you that it is back. The next cell breaks `squish()`.
"""),
        ("edit", TEXT, SQUISH_OK, SQUISH_MISTAKE),
        ("run", "", ["assert 'Ada   Lovelace' == 'Ada Lovelace'", "1 failed, 23 passed"]),
        ("md", "The test can fail. `git status` knows which file you touched, and `git restore` puts that file back as the last commit has it."),
        ("git", "status", ["modified:   src/cleaner/text.py"]),
        ("git", f"restore {TEXT}", []),
        ("git", "status", ["nothing to commit, working tree clean"]),
        ("run", "", ["24 passed"]),
        ("md", """
"Working tree clean" is the proof that nothing of the mistake is left.

## A refactoring that goes wrong

Three tidy-ups in `clean.py`, made in one go, which is exactly what the last course said not to do: new names in `rescale01()`, one step per line in `_snake()`, and an `if` in the loop of `clean_names()`. The next three cells make them.
"""),
        ("edit", CLEAN, RESCALE_OLD, RESCALE_NEW),
        ("edit", CLEAN, SNAKE_OLD, SNAKE_SLIP),
        ("edit", CLEAN, LOOP_OLD, LOOP_NEW),
        ("run", "", ["2 failed, 22 passed"]),
        ("md", "Red, in a refactoring. How much is there to search? Ask for the size of the change, then the change."),
        ("git", "diff --stat", ["src/cleaner/clean.py", "1 file changed"]),
        ("git", "diff", ["-    lo, hi = x.min(), x.max()", "+    low, high = x.min(), x.max()"]),
        ("md", """
Three changes, and the failing tests are about `clean_names()`, where two of them are. You could hunt. The rule from the last course is quicker: **red? undo the step.** The last commit is green, and one command takes you there.
"""),
        ("git", "restore .", []),
        ("git", "status", ["nothing to commit, working tree clean"]),
        ("run", "", ["24 passed"]),
        ("md", """
## Again, in steps, with a commit after each

Step 1: the names in `rescale01()`.
"""),
        ("edit", CLEAN, RESCALE_OLD, RESCALE_NEW),
        ("run", "", ["24 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_RESCALE}"', ["1 file changed, 3 insertions(+), 3 deletions(-)"]),
        ("md", "Step 2: `_snake()`, one step per line. The next cell makes the change as it was made the first time."),
        ("edit", CLEAN, SNAKE_OLD, SNAKE_SLIP),
        ("run", "", ["2 failed, 22 passed"]),
        ("md", "Red again, and now the diff is three lines long. Read it."),
        ("git", "diff", ['-    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")', "+    return name"]),
        ("md", "The old line ends in `.strip(\"_\")`. No new line does. Put it back and run the tests."),
        ("edit", CLEAN, SNAKE_SLIP, SNAKE_NEW),
        ("run", "", ["24 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_SNAKE}"', ["1 file changed, 3 insertions(+), 1 deletion(-)"]),
        ("git", "log --oneline", [M_SNAKE, M_RESCALE]),
        ("md", """
## Try it

Steps 1 and 2 of the lesson are what you have just done.

3. The third tidy-up is yours: the `if` in the loop of `clean_names()`. The lesson page shows the four lines. Make the change by hand (open `cleaner/src/cleaner/clean.py` from the folder icon, or write an `edit()` cell), run the tests, read `git diff`, and commit.
"""),
        ("try", "step 3"),
        ("run", "", []),
        ("md", """
4. Check that a test of your choice in `tests/test_clean.py` can fail, by changing its expected value. Run the tests, then get back with `git restore` and show with `git status` that you are back.
"""),
        ("try", "step 4"),
        ("run", "", []),
    ]


# --- Lesson 4: surname_first(), on a branch -----------------------------------

TEXT_IMPORT_2 = "from cleaner.text import only_digits, squish, surname_first\n"

SURNAME_TEST_1 = '''def test_surname_first_puts_the_last_word_first():
    assert surname_first("Ada Lovelace") == "Lovelace, Ada"
'''
SURNAME_TEST_2 = '''def test_surname_first_leaves_a_single_name_as_it_is():
    assert surname_first("Plato") == "Plato"
'''
SURNAME_TEST_3 = '''def test_surname_first_keeps_middle_names_with_the_first_name():
    assert surname_first("Ada King Lovelace") == "Lovelace, Ada King"
'''

SURNAME_HEAD = '''def surname_first(text):
    """Turn "Ada Lovelace" into "Lovelace, Ada"."""
'''
SURNAME_STUB = SURNAME_HEAD
SURNAME_1 = SURNAME_HEAD + '''    first, last = text.split()
    return f"{last}, {first}"
'''
SURNAME_2 = SURNAME_HEAD + '''    words = text.split()
    if len(words) == 1:
        return text
    first, last = words
    return f"{last}, {first}"
'''
SURNAME_3 = SURNAME_HEAD + '''    words = text.split()
    if len(words) == 1:
        return text
    first = " ".join(words[:-1])
    last = words[-1]
    return f"{last}, {first}"
'''

BRANCH = "surname-first"
M_SURNAME_1 = "Add surname_first() for a name of two words"
M_SURNAME_2 = "surname_first(): leave a single name as it is"
M_SURNAME_3 = "surname_first(): keep middle names with the first name"


def lesson_4() -> list[tuple]:
    return [
        ("clock", "2026-12-03T10:00"),
        ("run", "", ["24 passed"]),
        ("git", "status", ["On branch main", "nothing to commit, working tree clean"]),
        ("md", """
## A branch of your own

You have been on a branch all along: `main`. A branch is a name that points at a commit, and moves forward each time you commit. Make a second one for the new feature and step on to it.
"""),
        ("git", f"switch -c {BRANCH}", [f"Switched to a new branch '{BRANCH}'"]),
        ("git", "branch", [f"* {BRANCH}", "  main"]),
        ("md", """
The star marks where you are. Nothing else has changed: same files, same history. From here on, commits move `surname-first` forward and leave `main` where it is.

## Three turns, three commits

**Red.** `surname_first()` turns `"Ada Lovelace"` into `"Lovelace, Ada"`, for sorting a list of names.
"""),
        ("edit", T_TEXT, TEXT_IMPORT_1, TEXT_IMPORT_2),
        ("append", T_TEXT, SURNAME_TEST_1),
        ("append", TEXT, SURNAME_STUB),
        ("run", "", ["assert None == 'Lovelace, Ada'", "1 failed, 24 passed"]),
        ("md", "**Green**, and commit."),
        ("edit", TEXT, SURNAME_STUB, SURNAME_1),
        ("run", "", ["25 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_SURNAME_1}"', ["2 files changed"]),
        ("md", "**Red.** A single name."),
        ("append", T_TEXT, SURNAME_TEST_2),
        ("run", "", ["not enough values to unpack", "1 failed, 25 passed"]),
        ("md", "**Green**, and commit."),
        ("edit", TEXT, SURNAME_1, SURNAME_2),
        ("run", "", ["26 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_SURNAME_2}"', ["2 files changed"]),
        ("md", "**Red.** Middle names."),
        ("append", T_TEXT, SURNAME_TEST_3),
        ("run", "", ["too many values to unpack", "1 failed, 26 passed"]),
        ("md", "**Green**, and commit."),
        ("edit", TEXT, SURNAME_2, SURNAME_3),
        ("run", "", ["27 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_SURNAME_3}"', ["2 files changed"]),
        ("md", """
## Where the two branches are

In this log, the names in brackets show which commit each branch points at. `HEAD` is git's word for "where you are now".
"""),
        ("git", "log --oneline", [M_SURNAME_3, M_SNAKE]),
        ("md", """
## Step back on to main

Say what you expect the tests to report before you run the second cell.
"""),
        ("git", "switch main", ["Switched to branch 'main'"]),
        ("run", "", ["24 passed"]),
        ("md", """
24, not 27. Switching branches changed the files in the folder: on `main`, `surname_first()` and its tests do not exist. Nothing is lost; the three commits are on the other branch. All the while you were working, `main` stayed green and usable.

## Bring the feature in

The feature is finished and green, so `main` can have it. You merge *into* the branch you are on.
"""),
        ("git", f"merge {BRANCH}", ["Fast-forward", "2 files changed"]),
        ("run", "", ["27 passed"]),
        ("md", """
"Fast-forward": nothing had happened on `main` in the meantime, so git only had to move the name `main` forward three commits. The branch has done its job. Delete the name; the commits stay.
"""),
        ("git", f"branch -d {BRANCH}", [f"Deleted branch {BRANCH}"]),
        ("git", "log --oneline", [M_SURNAME_3, M_BASELINE]),
        ("md", """
## Try it

Steps 1 and 2 of the lesson are what you have just done.

3. An experiment to throw away. Make a branch called `experiment` and switch to it. Change `squish()` in any way you like, commit the change (the tests may even be red: this branch is going nowhere), and switch back to `main`. Run the tests. Then try `git branch -d experiment`, read what git says, and do what it suggests.
"""),
        ("try", "step 3: !cd cleaner && git switch -c experiment"),
        ("try", "step 3: the change, the commit, the switch back, and the delete"),
        ("md", """
4. A feature of your own, on a branch of its own: `initials()`, which turns `"Ada Lovelace"` into `"AL"`. Two turns of the cycle at least, a commit at each green, then merge it into `main` and delete the branch.
"""),
        ("try", "step 4"),
        ("run", "", []),
    ]


# --- Lesson 5: git bisect -----------------------------------------------------

NBAD_OLD = '''    n_bad = int(numbers.isna().sum() - x.isna().sum())
    if n_bad > 0:
        warnings.warn(f"{n_bad} value(s) could not be parsed as {what}", stacklevel=3)
'''
NBAD_NEW = '''    n_unparsed = int(numbers.isna().sum() - x.isna().sum())
    if n_unparsed > 0:
        warnings.warn(f"{n_unparsed} value(s) could not be parsed as {what}", stacklevel=3)
'''

SIZE_OLD = '        n=(value, "size"),\n'
SIZE_NEW = '        n=(value, "count"),\n'

PERCENT_OLD = '''    return _to_numbers(x, digits, "a percentage") / 100
'''
PERCENT_NEW = '''    percentages = _to_numbers(x, digits, "a percentage")
    return percentages / 100
'''

HALF_OLD = '''        return x * 0.0 + 0.5  # every value is the same: all 0.5, missing kept
'''
HALF_NEW = '''        middle = 0.5
        return x * 0.0 + middle  # every value is the same: all 0.5, missing kept
'''

M_TIDY_1 = "Refactor: rename n_bad to n_unparsed in _to_numbers()"
M_TIDY_2 = "Refactor: say count, not size, in summarise_by()"
M_TIDY_3 = "Refactor: name the percentages in parse_percent()"
M_TIDY_4 = "Refactor: name the middle value in rescale01()"
M_TEST = "Test that summarise_by() counts a row whose value is missing"

SUMMARISE_TEST = '''import pandas as pd

from cleaner.clean import summarise_by


def test_summarise_by_counts_a_row_whose_value_is_missing():
    scores = pd.DataFrame({
        "team": ["a", "a", "b"],
        "score": [1.0, None, 3.0],
    })
    assert summarise_by(scores, "team", "score")["n"].tolist() == [2, 1]
'''


def lesson_5() -> list[tuple]:
    return [
        ("clock", "2026-12-04T15:00"),
        ("run", "", ["27 passed"]),
        ("git", "status", ["nothing to commit, working tree clean"]),
        ("md", """
## Friday: four tidy-ups

Four small changes of structure to `clean.py`. For each: make the change, run the tests, commit. Every run is green.
"""),
        ("edit", CLEAN, NBAD_OLD, NBAD_NEW),
        ("run", "", ["27 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_TIDY_1}"', ["1 file changed"]),
        ("edit", CLEAN, SIZE_OLD, SIZE_NEW),
        ("run", "", ["27 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_TIDY_2}"', ["1 file changed"]),
        ("edit", CLEAN, PERCENT_OLD, PERCENT_NEW),
        ("run", "", ["27 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_TIDY_3}"', ["1 file changed"]),
        ("edit", CLEAN, HALF_OLD, HALF_NEW),
        ("run", "", ["27 passed"]),
        ("git", "add .", []),
        ("git", f'commit -m "{M_TIDY_4}"', ["1 file changed"]),
        ("git", "log --oneline", [M_TIDY_4, M_TIDY_1, M_SURNAME_3]),
        ("clock", "2026-12-07T09:30"),
        ("md", """
## Monday: a bug report

A classmate writes: "`summarise_by()` says team a has one row. It has two; one of them has no score yet. It gave 2 when I used it on Thursday."

**Red first**, as for any bug: reproduce it as a test. Put this one in a new file. A new file is untracked, and that will matter in a minute.
"""),
        ("write", T_SUMMARISE, SUMMARISE_TEST),
        ("run", "", ["assert [1, 1] == [2, 1]", "1 failed, 27 passed"]),
        ("md", """
The bug is real, and you have a test that shows it. It worked on Thursday, and Thursday's last commit is in your log: the one about middle names. Somewhere in the four commits since, it broke.

## Let git search

`git bisect` searches the history for you. Tell it that the commit you are on is bad, and which commit was good. (The page uses the hash from its own log. The cell below looks yours up by its message.)
"""),
        ("git", "bisect start", []),
        ("git", "bisect bad", []),
        ("git", f"bisect good <<{M_SURNAME_3}>>", ["Bisecting:"]),
        ("md", """
Git has put the files of a commit halfway between good and bad into your folder. Your new test file is still there, because git does not touch untracked files. Now hand git the command that tells good from bad. `pytest` finishes with code 0 when every test passes and with another code when one fails, which is exactly what `git bisect run` wants.
"""),
        # git 2.56 writes "is the first 'bad' commit", with quotation marks.
        ("git", "bisect run pytest", ["is the first", M_TIDY_2]),
        ("md", "Found. Always finish by putting yourself back where you started."),
        ("git", "bisect reset", []),
        ("git", "status", ["On branch main", T_SUMMARISE]),
        ("md", "## Look at the commit git named"),
        ("git", f"show <<{M_TIDY_2}>>", ['-        n=(value, "size"),', '+        n=(value, "count"),']),
        ("md", """
One line. `"size"` counts rows; `"count"` counts values that are not missing. The commit called itself a refactoring and changed behaviour that no test recorded.

## Undo that one commit

`git revert` makes a new commit that is the opposite of an old one. The history keeps both: the mistake, and its undoing.
"""),
        ("git", f"revert --no-edit <<{M_TIDY_2}>>", ["Revert", "1 file changed"]),
        ("run", "", ["28 passed"]),
        ("md", "Green, the new test included. Commit the test, so this behaviour is recorded from now on."),
        ("git", "add .", []),
        ("git", f'commit -m "{M_TEST}"', ["1 file changed"]),
        ("git", "log --oneline", [M_TEST, "Revert", M_TIDY_2]),
        ("md", """
## Try it

Step 1 of the lesson is what you have just done.

2. Do a search by hand, to see what `run` did for you. Start it the same way, with the commit about `n_unparsed` as the bad one and your first commit as the good one. At each stop run `pytest -k squish` yourself and answer `git bisect good` or `git bisect bad`. (No bug is hiding there, so every answer is the same. Count how many times git asks.) Finish with `git bisect reset`.
"""),
        ("try", "step 2: !cd cleaner && git bisect start, and so on"),
        ("md", """
3. Plant a bug of your own and find it. Make three small commits. In the middle one, break something that no test checks (for example, make `surname_first()` put a semicolon where the comma goes when there are middle names... if a test notices, pick something else). Write the test that shows the bug in a new file, and let `git bisect run pytest` find the commit. Then revert it and commit the test.
"""),
        ("try", "step 3"),
        ("run", "", []),
    ]


BUILDERS = {1: lesson_1, 2: lesson_2, 3: lesson_3, 4: lesson_4, 5: lesson_5}


# --- applying steps to a set of files ----------------------------------------

def start_files() -> dict[str, str]:
    """The package as the course Red, Green, Refactor in Python leaves it."""
    files = {}
    for name in FILES:
        path = START / name
        if path.exists():
            files[name] = path.read_text(encoding="utf-8")
    return files


def apply(files: dict[str, str], step: tuple) -> str | None:
    """Changes `files` as the step says. Returns the path it changed, if any."""
    kind = step[0]
    if kind == "write":
        files[step[1]] = step[2]
    elif kind == "append":
        files[step[1]] = files[step[1]].rstrip("\n") + "\n\n\n" + step[2]
    elif kind == "edit":
        _, path, old, new = step
        if files[path].count(old) != 1:
            raise SystemExit(f"tools/steps.py is out of date: expected exactly one "
                             f"{old[:60]!r} in {path}")
        files[path] = files[path].replace(old, new)
    else:
        return None
    return step[1]


def restores(step: tuple) -> bool:
    """True for a git step that puts files back as the last commit has them."""
    return step[0] == "git" and step[1].split()[0] == "restore"


def changes_history(step: tuple) -> bool:
    """True for a git step that a later lesson's notebook must repeat."""
    if step[0] != "git":
        return False
    words = step[1].split()
    return (words[0] in {"init", "config", "add", "commit", "switch", "merge", "restore", "revert"}
            or words[:2] == ["branch", "-d"])


def n_tests(files: dict[str, str]) -> int:
    return sum(("\n" + text).count("\ndef test_")
               for name, text in files.items() if name.startswith("tests/"))
