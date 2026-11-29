# Mastery objectives: evidence map and gaps

Instructor-facing. The student-facing checklist is [`reference/mastery-objectives.html`](reference/mastery-objectives.html) ([live page](https://acatlin.github.io/git-red-green-refactor/reference/mastery-objectives.html)). Keep the objective wording in the two files identical.

## How to read this

- Each objective is one observable "can do" statement with a single mastery criterion. There are no levels.
- Evidence is labelled by kind:
  - **Doing**: a "Try it" step, where the student types commands or writes code. "Guided" means the step has the student follow the page instead of deciding for themselves.
  - **Recognition**: a multiple-choice quiz question.
- Evidence ids refer to items by position:
  - `L4-T2` is Lesson 4, "Try it" step 2.
  - `L3-Q2` is Lesson 3, "Check yourself" question 2.
  - `L2-W1` is Lesson 2, warm-up question 1.
- The ids exist only in this file and on the student page. The lesson HTML has no matching `id` attributes, so inserting or reordering a step or question changes the ids below.
- Objective numbers are `lesson.sequence`. An objective sits under the lesson that introduces it, even when a later lesson supplies evidence.

Inventory: 20 objectives, 20 "Try it" steps, 35 quiz questions (25 "Check yourself", 10 warm-ups). Every question is mapped to at least one objective except L1-W1 and L1-W2, which recall the previous course (its objective 3.2). Every step is mapped except L1-T1 and L2-T1, which are set-up.

Unlike the two courses before, this one leaves a record an instructor can read: `git log --oneline` and `git log -p` in a student's repository show whether commits were small, whether tests travelled with their code, and whether refactorings were kept apart. Most of the "Doing" evidence below can be checked that way.

## Lesson 1: A green baseline

| # | Objective (you can…) | Lesson section | Doing | Recognition | Gaps |
|---|---|---|---|---|---|
| 1.1 | Say what a commit holds, and why you make one only when every test passes. | What git keeps | L1-T2 (guided) | L1-Q1, L1-Q5 | The "why" is recognition only. Git cannot show whether the tests were run before a commit. |
| 1.2 | Turn a project folder into a repository, and list in `.gitignore` the files that Python and pytest make for themselves. | Make the folder a repository; Say what git should never record | L1-T2 (guided), L1-T3 | L1-Q2 | The patterns are given. No step has the student decide what to ignore in a project of their own. |
| 1.3 | Stage your changes, read the staged list in `git status`, and commit with a message. | Stage, check, commit | L1-T2 (guided), L1-T4 | L1-Q3, L2-W1 | |
| 1.4 | Read `git status` and `git log`: say whether the working tree is clean, and find a commit's hash and message. | Read what you made | L1-T2 (guided), L1-T4 | L1-Q4, L2-W2 | Reading is not observable; the quiz covers "clean" and not the log. |

## Lesson 2: Commit on green

| # | Objective (you can…) | Lesson section | Doing | Recognition | Gaps |
|---|---|---|---|---|---|
| 2.1 | Place the commit in the cycle: after each arrival at green, and never at red. | Where the commit goes in the cycle | L2-T2 (guided), L2-T3 | L2-Q1 | A student can commit at red and nothing stops them. A pre-commit hook would; it is not taught. |
| 2.2 | Read `git diff` before you commit, and say which lines were put in and which were taken out. | Read the change before you record it | L2-T2 (guided), L2-T3 | L2-Q2, L3-W1 | Whether the diff was read leaves no trace. |
| 2.3 | Keep a change of behaviour, with its test, and a change of structure in separate commits. | Where the commit goes in the cycle; Second turn | L2-T2 (guided), L2-T4 | L2-Q3, L2-Q5, L3-W2 | Visible in `git log -p`. L2-Q3 describes untangling a mixed change, which no step practises. |
| 2.4 | Write a commit message of one line, as an instruction, that names the behaviour or starts `Refactor:`. | What to write in the message | L2-T3, L2-T4 | L2-Q4 | Visible in `git log --oneline`. Messages with a body (a second paragraph) are not taught. |

## Lesson 3: Back to green

| # | Objective (you can…) | Lesson section | Doing | Recognition | Gaps |
|---|---|---|---|---|---|
| 3.1 | Discard everything since the last commit with `git restore`, and show with `git status` that nothing of it is left. | The command; A deliberate mistake, undone by git | L3-T1 (guided), L3-T4 | L3-Q1, L3-Q2, L4-W1 | A restore leaves no trace in the history, so it cannot be checked afterwards. |
| 3.2 | At a red, read `git diff` as the list of every line that could be the cause. | A refactoring that goes wrong | L3-T2 (guided) | L3-Q5, L4-W2 | Guided only: the page says where the slip is. |
| 3.3 | Choose between repairing a slip and restoring; after a restore, take a smaller step and commit at its green. | Again, in steps; Which undo? | L3-T2 (guided), L3-T3 | L3-Q3 | The choice is made by the page in L3-T2. L3-T3 is a refactoring that should stay green, so it exercises the commit and not the choice. |
| 3.4 | Say what `git restore` destroys, and why committing at every green keeps that small. | The command; Common trap | | L3-Q4 | Recognition only. Nobody should be made to lose work to learn this. |

## Lesson 4: A branch for a feature

| # | Objective (you can…) | Lesson section | Doing | Recognition | Gaps |
|---|---|---|---|---|---|
| 4.1 | Say what a branch is, and what happens to `main` while you commit on another branch. | What a branch is; Where the two branches are | L4-T1, L4-T2 (guided) | L4-Q1, L4-Q2, L5-W1 | |
| 4.2 | Build a feature on a branch of its own, with a commit at each green. | Three turns, three commits | L4-T2 (guided), L4-T4 | | No quiz question. After a fast-forward merge and a deleted branch, the history does not show that a branch was used. |
| 4.3 | Switch between branches from a green and clean state, and predict what the files and the tests will show. | Step back on to main; Common trap | L4-T2 (guided), L4-T3 | L4-Q3, L4-Q5 | Prediction cannot be observed. No step has the student meet the refused switch. |
| 4.4 | Merge a finished, green branch into `main`, run the tests, and delete the branch. | Bring the feature in | L4-T2 (guided), L4-T4 | L4-Q4, L5-W2 | Every merge is a fast-forward. A merge of two branches that have both moved, and a conflict, are out of scope. |

## Lesson 5: Find the commit that broke it

| # | Objective (you can…) | Lesson section | Doing | Recognition | Gaps |
|---|---|---|---|---|---|
| 5.1 | Reproduce a reported bug as a failing test in a new file, and name a good commit and a bad one. | Monday: a bug report | L5-T1 (guided), L5-T3 | L5-Q1, L5-Q3 | In L5-T3 the student plants the bug, so they already know the good commit. |
| 5.2 | Find the commit that introduced a bug with `git bisect run pytest`, and say how git reads the result of the tests. | Let git search | L5-T1 (guided), L5-T2, L5-T3 | L5-Q2 | With four commits to search, reading four diffs would also work. The lesson says so; the saving is asserted, not felt. |
| 5.3 | Read the commit git names with `git show`, undo it with `git revert`, and commit the test. | Look at the commit git named; Undo that one commit | L5-T1 (guided), L5-T3 | L5-Q4 | The revert applies cleanly by design. A revert that conflicts, and a fix written by hand, are not practised. |
| 5.4 | Say why small commits made at green make the search useful, and what a green run does not tell you. | Look at the commit git named | L5-T4 | L5-Q5 | L5-T4 is written, with no answer key. |

## Gaps that recur

In the order I would fix them.

1. **Nothing enforces the rule.** "Commit only on green" is a habit; git will record a red state without complaint. A pre-commit hook that runs pytest would enforce it, and is the first thing in "Not yet taught".
2. **Guided doing.** L1-T2, L2-T2, L3-T1, L3-T2, L4-T2 and L5-T1 follow the page. Each lesson has at least one unguided step after it, but objectives 1.1, 3.2 and 3.4 have guided or recognition evidence only.
3. **The search space is small.** Lesson 5 searches four commits. A student's own repository will not have a long history until they have used git for some weeks.
4. **No answer key** for the unguided steps (`only_digits(None)`, `initials()`, the planted bug). The finished example holds only the guided steps.
5. **One computer.** Everything was run on Windows with Git for Windows. Linux is covered by CI through the notebooks; macOS not at all.

## Not yet taught

No objectives are written for these. Each needs a source read first, or is another course's subject; see `RESOURCES.md` and `MISSION.md`.

- A pre-commit hook that runs the tests (*Pro Git* 8.3 and `githooks` were read; no lesson is written).
- Merges of branches that have both moved, and conflicts.
- `git stash`, `git commit --amend`, `git reset`, tags.
- Remotes, GitHub, pull requests and continuous integration.
