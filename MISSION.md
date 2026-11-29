# Mission: Commit on Green (git for red, green, refactor; a course for graduate data science students)

## Why
Andy's students finish Red, Green, Refactor in Python (`acatlin/python-red-green-refactor`) able to build and reshape code in small, tested steps. That course's own notes name what is missing: "Undo without version control. Lesson 3's rule 'red? undo the step' relies on the editor's undo", and "Committing at each green is the natural companion of the cycle". This course supplies it. Students leave with git as part of the loop: every green is recorded, the last green is one command away, a half-built feature does not disturb the finished package, and a bug that no test caught can be traced to the commit that caused it. It is delivered as GitHub Pages, in the same form as the two courses before it.

## Success looks like
- A student starts a piece of work from a state that is green and clean, and can say what each word means.
- A student commits after each arrival at green and never at red, reads `git diff` before each commit, and keeps a change of behaviour (with its test) and a change of structure in separate commits with messages that say which is which.
- A student whose refactoring goes red reads the diff, and either repairs the slip or runs `git restore` and takes a smaller step, without hesitating over the choice.
- A student builds a feature on a branch, predicts what the tests report on `main` in the meantime, merges when the test list is empty and the run is green, and deletes the branch.
- A student handed a bug report writes the failing test, lets `git bisect run pytest` find the commit, reads it, reverts it, and commits the test.
- Every page has a short multiple-choice quiz, and the site is live at https://acatlin.github.io/git-red-green-refactor/.

## Constraints
- Audience: students who have completed Unit Testing in Python and Red, Green, Refactor in Python. They can run the cycle in the installed `cleaner` package. No experience of git or of any version control is assumed.
- Students type commands, tests and code by hand. No AI-generated tests, code or commit messages in this course.
- Delivery: static HTML on GitHub Pages, repo `acatlin/git-red-green-refactor`, everything pushed to `main`.
- Every command, code block and output shown must come from a real run, and claims must cite a primary source.
- Lessons are short (25 to 30 minutes) and each has a quiz.
- Same page design, quiz rules, versions (pandas 2.2.3, pytest 9.2.0) and Colab arrangement as the two courses before.
- Local git only. A student needs no account anywhere and uploads nothing.

## Out of scope
- GitHub, remotes, `clone`, `push` and `pull`, pull requests and code review, and continuous integration. Andy's courses on GitHub branches and on pull requests cover these.
- Merges where both branches have moved, merge conflicts, and rebasing. Every merge in the course is a fast-forward.
- `git stash`, `git reset`, `git commit --amend`, tags, `git add -p`, and hooks (a pre-commit hook that runs the tests is the obvious next step; see `NOTES.md`).
- Working test-first itself, and refactoring technique. Those were the last course.
- Automating the loop ("test && commit || revert"). It is described in one box in Lesson 3 as where the idea leads, and not taught.
- Other version control systems and graphical git tools.
