# Commit on Green Resources

All entries below were fetched and read on 2026-11-29 unless marked otherwise. Quotations in the lessons were checked against the fetched text.

## Knowledge

- [Scott Chacon and Ben Straub, *Pro Git*, 2nd edition](https://git-scm.com/book/en/v2) (published by the git project; Creative Commons Attribution Non Commercial Share Alike 3.0)
  The textbook behind every lesson. Sections read, and what each is used for:
  - [1.3 "What is Git?"](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F): a commit as a snapshot ("Git basically takes a picture of what all your files look like at that moment"); the three sections of a project ("the working tree, the staging area, and the Git directory"). Lesson 1.
  - [2.1 "Getting a Git Repository"](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository): what `git init` creates.
  - [2.2 "Recording Changes to the Repository"](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository): tracked and untracked; `.gitignore` "before you get going"; `git diff` ("To see what you've changed but not yet staged"); "the commit records the snapshot you set up in your staging area". Lessons 1 and 2.
  - [2.3 "Viewing the Commit History"](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History): `git log` and `--oneline`.
  - [2.4 "Undoing Things"](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things): "`git restore <file>` is a dangerous command"; "anything that is committed in Git can almost always be recovered… anything you lose that was never committed is likely never to be seen again". Lesson 3. The second quotation sits in the older `git checkout -- <file>` part of the page, not the `git restore` part; it is about the same act.
  - [3.1 "Branches in a Nutshell"](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell) and [3.2 "Basic Branching and Merging"](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging): "A branch in Git is simply a lightweight movable pointer to one of these commits"; `HEAD`; fast-forward; deleting a merged branch. Lesson 4. Both sections use `git checkout`; a note in 3.1 gives the `git switch` equivalents.
  - [5.2 "Contributing to a Project", "Commit Guidelines"](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project): "try to make each commit a logically separate changeset"; a first line of "no more than about 50 characters"; "Write your commit message in the imperative". Lesson 2.
  - [7.10 "Debugging with Git", "Binary Search"](https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git): `git bisect start`, `bad`, `good`, `run`, `reset`. Lesson 5. The page gives no formula for the number of steps; Lesson 5's "a thousand commits need only about ten answers" is arithmetic (2 to the power 10 is 1,024), not a quotation.
  - [8.3 "Git Hooks"](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks): read for the pre-commit hook; not used in a lesson (see "Ideas for later" in `NOTES.md`).
- [Git reference manual](https://git-scm.com/docs) (the pages are those of git 2.54 to 2.56; every command taken from them was run on git 2.52.0)
  Pages read: `git-init` (`-b`; the default name is "currently `master`, but this will change to `main` when Git 3.0 is released"), `git-config` (`user.name`, `user.email`, `core.autocrlf`), `gitignore` (comments, a trailing slash, "Files already tracked by Git are not affected"), `git-commit`, `git-diff`, `git-log`, `git-restore` (the default source; `--staged`; the page no longer calls the command experimental), `git-switch` (`-c`; not marked experimental either), `git-merge` ("Fast-forward merge"), `git-branch` (`-d`), `git-revert`, `git-bisect` (the exit codes that `git bisect run` reads), `git-stash` and `githooks` (not used).
- [Git reference, `gitworkflows`, "Separate changes"](https://git-scm.com/docs/gitworkflows)
  The git project's own statement of the rule this course teaches. Use for: "split your changes into small logical steps, and commit each of them. They should be consistent, working independently of any later commits, pass the test suite, etc."; "Don't be afraid of making too small or imperfect steps along the way."
- [Martin Fowler, "Diff Debugging"](https://martinfowler.com/bliki/DiffDebugging.html) (4 December 2023; first posted 2004)
  The best single source for the course. Use for: "As long as I commit after every green test run, I can use diff debugging should one of those slower tests fail"; "It helps greatly to have small commits… That way when we find the guilty commit, we can more easily narrow down what happened"; "If we can write a test that will show the presence of the bug, then git bisect can use that too".
- [Kent Beck, "SB Changes"](https://medium.com/@kentbeck_7670/bs-changes-e574bc396aaa) (21 May 2019)
  Use for: "there are two kinds of changes — behavior changes and structure changes. Always be making one kind of change or the other, but never both at the same time." Medium refuses automated fetches; read in the Internet Archive's copy, https://web.archive.org/web/20240121221735/https://medium.com/@kentbeck_7670/bs-changes-e574bc396aaa.
- [Kent Beck, "Structure & Behavior PRs"](https://newsletter.kentbeck.com/p/structure-and-behavior-prs) (11 February 2021)
  Use for: "Constrain PRs to only contain one kind of change or the other. Never both." Not quoted in a lesson (it is about pull requests); it supports Lesson 2's rule.
- [Kent Beck, "test && commit || revert"](https://medium.com/@kentbeck_7670/test-commit-revert-870bbd756864) (28 September 2018)
  Use for: the box in Lesson 3. "If the tests fail, then the code goes back to the state where the tests last passed." "If you don't want a bunch of code wiped out then don't write a bunch of code between greens." Beck presents it as an experiment ("I don't suggest you try 'test && commit || revert' because it's better than what you do now"), and the lesson says so. Read in the Internet Archive's copy, https://web.archive.org/web/20240123194242/https://medium.com/@kentbeck_7670/test-commit-revert-870bbd756864.
- [Clare Sudbery, "Refactoring: This class is too large"](https://martinfowler.com/articles/class-too-large.html) (14 April 2020, on martinfowler.com)
  Use for: "By making small changes and small commits, I can see which change caused the tests to fail and I only need to rewind / examine a small amount of code to find the problem." Lesson 3.
- [Martin Fowler, "Patterns for Managing Source Code Branches"](https://martinfowler.com/articles/branching-patterns.html) (28 May 2020)
  Use for: Feature Branching ("Put all work for a feature on its own branch, integrate into mainline when the feature is complete"). The article as a whole argues for integrating often and is wary of long-lived branches; Lesson 4 cites it for the pattern and says to keep branches short.
- [pandas, "Contributing to pandas"](https://pandas.pydata.org/docs/development/contributing.html)
  Use for: a scientific Python project asking for a branch for each piece of work ("create a feature branch for making your changes"; "Keep any changes in this branch specific to one bug or feature").
- [The Turing Way, "The git commit Command"](https://book.the-turing-way.org/reproducible-research/vcs/vcs-git-commit)
  Use for: commit messages, for researchers ("It is also a good practice to use the imperative present tense in these messages").
- [GitHub, `Python.gitignore`](https://github.com/github/gitignore/blob/main/Python.gitignore)
  Use for: Lesson 1's three patterns. The template has `__pycache__/`, `.pytest_cache/` and `.venv` (with no slash).
- [Python documentation, `venv`](https://docs.python.org/3/library/venv.html)
  Use for: "Changed in version 3.13: `venv` now creates a `.gitignore` file for Git by default."
- [pytest, "Exit codes"](https://docs.pytest.org/en/stable/reference/exit-codes.html)
  Use for: Lesson 5. 0, "All tests were collected and passed successfully"; 1, "Tests were collected and run but some of the tests failed". (The page lists seven codes, 0 to 6.)
- Everything in `RESOURCES.md` of the two earlier courses still applies and was not fetched again.

## Wisdom (Communities)

- [Software Carpentry, "Version Control with Git"](https://swcarpentry.github.io/git-novice/): the lesson most research groups teach from. Episode 4 was read for its advice on messages; a good second explanation for a student who wants one.
- [Git's mailing list and its "SubmittingPatches" guide](https://git-scm.com/docs/SubmittingPatches): "Make separate commits for logically separate changes." How the people who write git ask for commits.
- The class itself: instructor and classmates. Use for: comparing histories (`git log --oneline`) after Lesson 2, where students' choices of what goes in a commit differ most.

## Gaps

- No primary source was found for the phrase "commit on green". The practice is quoted from Fowler, Beck and the git project; the phrase is used as this course's own shorthand, and Lesson 1 says so.
- No source by Fowler says, in so many words, "go back to the last green commit when a refactoring fails". Lesson 3 rests on Beck's "test && commit || revert", on Sudbery, and on the last course's sources for "red? undo the step". Fowler's book *Refactoring* and Beck's book *Tidy First?* were not read.
- The `Refactor:` prefix on commit messages is this course's convention. No source read prescribes it. (The widely used "Conventional Commits" format has `refactor:`; it was not read and is not cited.)
- The two posts by Beck on Medium could not be fetched directly (HTTP 403) and were read in Internet Archive snapshots. The lessons link to the Medium addresses.
- Google Colab's git was not checked in a live session. Google's own list of what the runtime holds ([`googlecolab/backend-info`](https://github.com/googlecolab/backend-info), `apt-list.txt`, read 2026-11-29) gives git 2.43.0 on Ubuntu 24.04 with Python 3.13. Every command in the course exists in 2.43; the wording of a few hints differs from 2.52.
- The notebooks have not been run in a real Colab session.
- Nothing was tried on macOS.
- No source read says how git practice should differ for exploratory analysis in notebooks. The course stays with functions in a package.

## Findings from running the code (not in the docs above)

- A virtual environment made by Python 3.13 or later, and pytest's `.pytest_cache`, each hold a `.gitignore` of their own containing `*`. So in a new repository `git status` lists neither, with no `.gitignore` written by the student. The `__pycache__` folders are hidden in a different way: `git status` shows only `src/` and `tests/`, the untracked folders that contain them. `git status --ignored`, after Lesson 1, lists `.pytest_cache/`, `src/cleaner/__pycache__/` and `tests/__pycache__/`.
- `git commit` with no `user.name` set stops with "Author identity unknown" and prints the two `git config --global` commands to run.
- With the settings Git for Windows installs (`core.autocrlf=true`), `git add` of a file whose lines end in LF prints "warning: in the working copy of '…', LF will be replaced by CRLF the next time Git touches it". Lesson 1 has a box about it. The replay switches the system settings off, so the pages show the output without it.
- `git log --oneline` shows the branch names in brackets only when it is writing to a terminal. The replay sets `log.decorate=short` to get what a student sees; the notebooks set the same thing in their set-up cell.
- `git restore` and `git switch` print nothing or one line; `git restore` leaves untracked files alone, as do `git bisect` and `git revert` (Lesson 5 depends on that).
- `git switch` with an uncommitted change: if the file is the same on both branches, the change is carried across and git prints `M	src/cleaner/text.py`; if the file differs, git stops with "Your local changes to the following files would be overwritten by checkout" and "Please commit your changes or stash them before you switch branches."
- `git branch -d` on a branch that has not been merged: "error: the branch 'experiment' is not fully merged" and a hint to use `git branch -D`. Lesson 4's step 3 relies on it.
- In pandas 2.2.3, `groupby(...).agg(n=(value, "size"))` counts rows and `"count"` counts values that are not missing; for data with nothing missing both give the same integer column, so all 27 tests pass after the change. This is Lesson 5's bug.
- `git bisect good` with four commits between good and bad goes straight to the second of them ("1 revision left to test after this (roughly 1 step)"), and `git bisect run pytest` needs two runs. With the first commit as good and the first tidy-up as bad (step 2 of Lesson 5's "Try it"), git asks three times.
- git 2.56.1 (GitHub's Linux runner, 2026-11-29) words three of Lesson 5's lines differently from 2.52: "status: waiting for both 'good' and 'bad' commits", "is the first 'bad' commit" and "bisect found first 'bad' commit", with quotation marks. The page shows 2.52's wording and its colophon mentions the change. The same run produced the same 15 commit hashes on Linux as on Windows.
- In a notebook on Linux a `!` command runs in a terminal, so git colours its output and writes the `+` or `-` of a diff line and the rest of the line as two coloured pieces. `tools/check_notebooks.py` removes the colour codes before it looks for expected text.
- `git bisect run pytest` works on Windows with Git for Windows as it does on Linux: git finds `pytest` on the PATH of the active environment.
- `git revert` of the second tidy-up, with two later commits touching other lines of the same file, applies cleanly ("Auto-merging src/cleaner/clean.py").
- pytest's exit code is 5 when no test is selected (`-k` with a word that matches nothing) and 4 when a file named on the command line does not exist; `git bisect run` would call both "bad".
- The environment used to capture output also holds Jupyter packages, one of which adds a `plugins: platformdirs-…` line to pytest's header. A student's environment does not, so the pages leave the line out and the checker ignores it.
- Run on 2026-11-29 with git 2.52.0.windows.1, Python 3.13.5, pytest 9.2.0 and pandas 2.2.3.
