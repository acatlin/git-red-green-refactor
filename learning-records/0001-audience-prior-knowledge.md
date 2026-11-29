# Audience has finished both testing courses, and has not used git

Andy said on 2026-11-29, in the `p_tests` workspace: "now create a git-based course to support enhanced testing with red green refactoring, etc. put this in ..\git_tests and use same criteria (including GitHub repo with enabled github pages)". "Same criteria" is read as the criteria of `red_green`, built earlier the same day: the same principles and assumptions as `p_tests`, with the student one course further on.

## What lessons can assume
Everything in the mastery objectives of Unit Testing in Python and of Red, Green, Refactor in Python:
- Assertions, test functions, reading a pytest report, edge cases, `pytest.raises()` and `pytest.warns()`.
- The `cleaner` package: `src/` layout, a virtual environment, an editable install, plain `pytest`, and `-k`.
- The cycle: a test list, one item at a time, the right red, the least code, a look after every green.
- Refactoring on green in small steps, with no test edited; "red? undo the step".
- The three kinds of change (add behaviour, change behaviour, change structure), and reproducing a bug as a failing test.
- Deliberate mistakes to check that a test can fail.

## What lessons must not assume
- Any use of git. The learning record of the last course says: "Version control. Nothing in either course teaches git." So Lesson 1 starts at `git --version`.
- A GitHub account, or any wish to publish the work.
- Comfort in a terminal beyond activating an environment and typing `pytest`. Commands are given whole; flags are explained when first used; the pager (`q` to leave) and the editor that `git commit` opens without `-m` are mentioned because they trap beginners.
- That the student still has their package. `examples/cleaner-start` and the notebooks rebuild it, and from Lesson 2 on the notebooks rebuild the commits as well.
- Comprehensions, generator expressions, or regular expressions beyond what `clean.py` already holds. `only_digits()` uses a `for` loop, and `surname_first()` uses `split()`, slices and `join()`, all of which the last course used.

## Implications
- Git is introduced as the missing piece of a rule the students already follow, not as a subject of its own. Each lesson opens from something the last course told them to do.
- The examples stay in the same package and are deliberately small, so that the only new thing in each lesson is the git.
- Only the commands the loop needs are taught (about a dozen), with the modern spellings (`git switch`, `git restore`), and `git init -b main` so that no student meets the `master`/`main` question.
- Everything is local. Publishing and collaboration belong to Andy's GitHub courses.

## Not known
- Whether some students already use git (many will have cloned a repository). The course loses nothing if they do; Lessons 1 and 4 will be quick for them.
- Whether Andy wants this course to lead into `github_branches` or `gh_pr`. Those assume "basic GitHub skills (clone/add/commit/push)"; this course teaches add and commit, and not clone or push.
- How the students' own computers are set up (Git for Windows, Xcode's git on a Mac). Only Git for Windows 2.52.0 and Linux were tried.
