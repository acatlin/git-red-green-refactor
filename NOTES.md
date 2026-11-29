# Working notes

## Who the lessons are for
The learner in this workspace is Andy's students, not Andy. Lessons speak to a first-semester graduate data science student who has finished Unit Testing in Python and Red, Green, Refactor in Python, and has not used git. The "ask your teacher" reminder in each lesson points to instructor, classmates, or an AI assistant.

## What Andy asked for (2026-11-29)
- "now create a git-based course to support enhanced testing with red green refactoring, etc."
- "put this in ..\git_tests"
- "use same criteria (including GitHub repo with enabled github pages)"

## Decisions made while building (Claude, 2026-11-29; Andy has not reviewed these)
- Repo: public, `acatlin/git-red-green-refactor`, GitHub Pages from `main` (root). Course title: "Commit on Green", with the line "Git for red, green, refactor in Python" under it on the home page. The folder is `git_tests` as asked; the repository name follows `python-red-green-refactor`.
- "Same criteria" was read as: everything `red_green` did. Five lessons of 25 to 30 minutes, one skill each, a quiz on every lesson page, the shared stylesheet and script, real output only, primary sources cited, a Colab notebook for each lesson, the same checks, CI, and the same set of design documents.
- **Git is taught from nothing, and only locally.** The last course's records say the students may not know git. No remote, no GitHub account, no push. Andy's `github_branches` and `gh_pr` courses cover those and assume "clone/add/commit/push"; this course supplies add and commit and stops there. If Andy wants a bridge to those courses, a sixth lesson on `git remote add` and `git push` would be it.
- The five skills: a green baseline (init, ignore, add, commit, status, log); commit on green (the commit in the cycle, diff, one kind of change in a commit, messages); back to green (restore); a branch for a feature (switch, merge, delete); find the commit that broke it (bisect run, show, revert). Each answers something the last course asked for: its `OBJECTIVES.md` lists "Undo without version control" as a gap and "Committing at each green" as not yet taught.
- Commands are the modern spellings: `git switch` and `git restore` (git 2.23, 2019), `git init -b main` (git 2.28, 2020). `git checkout` is mentioned once, where Lesson 4 sends students to a chapter of *Pro Git* that uses it.
- The course carries on in the `cleaner` package. `examples/cleaner-start` is a copy of `red_green/examples/cleaner` (22 tests).
- Examples added to the package: `only_digits()` in `text.py` (Lesson 2, two tests); renamed variables in `rescale01()` and a three-line `_snake()` (Lesson 3, no tests); `surname_first()` (Lesson 4, three tests); four small tidy-ups in `clean.py`, one of which is reverted, and a test for `summarise_by()` in a new file, `tests/test_summarise.py` (Lesson 5). The new functions are deliberately not the ones the last course set as unguided exercises (`initials()`, `parse_yes_no()`, `age_band()`), except that Lesson 4's last "Try it" step offers `initials()` again, with a note for students who already built it.
- **Lesson 5 has the student make a mistake on purpose without being told which step is the mistake.** Tidy-up 2 changes `"size"` to `"count"` in `summarise_by()`, described as "the plainer word". All 27 tests pass, and it changes the count for groups with missing values. The page reveals it only after `git bisect` names the commit. This is the one place in the three courses where a page tells a student to type something wrong and presents it as right. It is there because the discovery is the lesson; the commit is reverted before the lesson ends, and `examples/cleaner` holds the corrected code. If Andy would rather the page were open about it from the start, say so in the table and lose the surprise.
- The `Refactor:` prefix for commits that change structure is this course's convention, and the pages say so. It makes the two kinds of commit visible in the log.
- "Commit on green" and "green and clean" are this course's phrases. Neither is presented as a quotation.
- Lesson 5's test goes in a new file so that it is untracked and survives git's moving between commits. A new test appended to a tracked test file would also usually survive, but not always, and explaining when is beyond the lesson.
- Kent Beck's "test && commit || revert" is described in one box in Lesson 3 and not taught, in line with his own framing of it as an experiment.
- The stylesheet is `red_green/assets/course.css` unchanged. The script differs only in its storage key (`git-red-green-refactor:scores`), so quiz scores of the three courses, which share the origin `acatlin.github.io`, do not overwrite each other.
- `.gitattributes` forces LF line endings in this repository, so that the example files are byte-for-byte the same on Windows and Linux.

## How the output on the pages was made
- `tools/replay.py` carries out `tools/steps.py` in a temporary folder with a real git and a real pytest. It gives git an empty configuration, which the lesson's own `git config --global` commands then fill in with "Your Name" and "you@example.com", and it sets the date of every commit (Monday 30 November 2026 for Lesson 1, a day later for each lesson, the following Monday for Lesson 5's bug report).
- Because the files, the author and the dates are fixed, **the commit hashes are the same on every run**, on Windows and on Linux, and the pages quote them. `check_outputs.py` checks them like any other line of output. Changing any file content or commit message in `steps.py` changes every hash from that commit on; `python tools/check_outputs.py --dump` prints the new ones.
- A student's hashes are different, and every lesson says so. Lesson 5 is the only one where the student has to type a hash; the page marks those commands "the hash is this page's; use yours".
- The replay turns on `log.decorate`, so `git log --oneline` shows `(HEAD -> main)` as it does in a terminal. Without it, captured output has no branch names.
- The replay switches off git's system-wide settings. On a real Windows computer `git add` therefore prints one extra warning (LF and CRLF) that the pages do not show; Lesson 1 has a box about it.

## Google Colab notebooks (design choices are Claude's, not yet reviewed)
- One notebook per lesson, linked from a "Run it in your browser" box and from the index, as in the last two courses.
- Every notebook saves the package the course starts from, installs it, and then **replays the commits of all earlier lessons** in one generated cell per lesson, so the repository has a real history. (The last course's notebooks only had to write the files as the previous lesson left them.)
- Where a page types a hash, the notebook calls `find_commit("part of the message")`, a helper defined in its set-up cell, and IPython puts the result into the `!` line. This also keeps the notebooks runnable on Windows, where `$(…)` does not work in a `!` line.
- The set-up cell runs `git config --global log.decorate short`, because a notebook is not a terminal.
- The notebooks run `git config --global user.name "Your Name"`. In Colab that affects one throwaway session. `tools/check_notebooks.py` sets `GIT_CONFIG_GLOBAL` to a temporary file so that running the check never changes the settings of the person running it.
- Not yet verified in a real Colab session (needs a signed-in Google account): that the links open, that the install cell finishes without a "Restart session" prompt, and that Colab's git (2.43.0, by Google's own list) prints nothing that contradicts a page. The notebooks are executed on Windows (Python 3.13, git 2.52) locally and on Linux (Python 3.13) in CI.

## Conventions
- `tools/steps.py` is the single description of what happens in each lesson. To change a lesson's steps: edit `steps.py`, run `python tools/check_outputs.py --write-example` (which replays everything and rewrites `examples/cleaner` and its `HISTORY.txt`), run `python tools/build_notebooks.py`, then edit the lesson page and run `check_outputs.py` again until every quoted line is found.
- Every lesson links `assets/course.css` and `assets/course.js`; no page-specific CSS or JS.
- Lesson files: `lessons/000N-dash-case.html`. Each has: eyebrow, h1, lede, "By the end you can", Colab box, warm-up quiz on the previous lesson (Lesson 1's is on the previous course), teaching sections with margin citations, "Try it", "Check yourself" quiz, primary source box, ask box, pager.
- The steps of the cycle are marked with `<span class="phase red">Red</span>`, `phase green` and `phase refactor`.
- Test lists are shown in `<pre class="tree">` with `[ ]`.
- Code figures: `class="code py"` for Python, `code sh` for terminal commands and for `.gitignore` (both get a copy button), `code out` for output, with `pass` or `fail` to colour the edge.
- Where a command contains a hash, its caption says "the hash is this page's; use yours".
- Quiz options: exactly four, one `data-correct`, equal word counts, similar character lengths. `python tools/check_site.py` enforces this and checks links.
- Glossary terms (`reference/glossary.html`) are used in one sense everywhere. "Staging area", not "index" (the reference manual's word, mentioned once). "Working tree", not "working directory". "Clean" is about files and "green" is about tests; do not use one for the other.
- All output shown is real. Pages show reports and diffs cut to the lines discussed and say so in the caption and the colophon. The folder in `git init`'s message is replaced with `C:/Users/you/…`.
- The finished example holds exactly what a student has after the guided steps of Lessons 1 to 5 (28 tests, 15 commits). Steps a student does unguided are not in it.
- Mastery objectives live in two files with identical wording: `reference/mastery-objectives.html` (students) and `OBJECTIVES.md` (instructor). Evidence ids are positional, so adding, removing or reordering a "Try it" step or quiz question means updating both.
- British spelling, as in the last two courses (behaviour, colour, summarise).

## Ideas for later
- A pre-commit hook that runs pytest, so that a red commit is refused. *Pro Git* 8.3 and the `githooks` page were read for it. It needs a shell script and, on Windows, some care; a lesson of its own.
- A bridge lesson to GitHub: `git remote add`, `git push`, and what a clone is, leading into `github_branches`.
- A merge where both branches have moved, and a small conflict in a test file.
- `git stash` for "I am halfway through something and need to look at `main`".
- A longer history to search in Lesson 5 (a prepared repository of fifty commits to download), so that the saving from bisecting is felt and not only described.
