"""Checks that the output shown in the lessons still comes from a real run.

From the repo root, in an environment with pandas and pytest, and with git:

    python tools/check_outputs.py            # check the pages
    python tools/check_outputs.py --dump     # also print everything the runs printed
    python tools/check_outputs.py --write-example   # rewrite examples/cleaner

It copies examples/cleaner-start to a temporary folder and replays every step
of every lesson from tools/steps.py: each file a student writes, each edit,
each git command, each run of pytest. Then it checks that

  * every command printed what steps.py says it should (`1 failed, 22 passed`,
    `nothing to commit, working tree clean`...),
  * every line of every <figure class="code out"> block in lessons/ appears in
    what was printed,
  * the files at the end are exactly the files in examples/cleaner, and the
    history is exactly examples/cleaner/HISTORY.txt.

The package is not installed for this. The replay puts the temporary copy's
src/ folder on PYTHONPATH, which makes `from cleaner.clean import ...` work the
way the student's editable install does, and prints the same report.

The commit hashes on the pages are real too: tools/replay.py fixes the name,
the address and the date of every commit, so a replay makes the same hashes on
any computer. (A student's hashes differ, and the pages say so.)

This is a maintenance aid, not a CI check: the pages quote one particular set
of versions, so a new git, pytest or pandas can change the wording. Lines that
are expected to differ between machines are ignored: the `platform`,
`rootdir:` and `plugins:` lines, and timings.
"""
from __future__ import annotations

import html
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import steps  # noqa: E402
from replay import Replay  # noqa: E402

ROOT = steps.ROOT
HISTORY = "HISTORY.txt"


def replay_all(tmp: Path, dump: bool) -> tuple[str, list[str], dict[str, str], str]:
    """Runs every lesson. Returns (all output, problems, the files at the end, the log)."""
    replay = Replay(tmp)
    out: list[str] = []
    problems: list[str] = []
    for n, builder in steps.BUILDERS.items():
        for i, step in enumerate(builder(), 1):
            text = replay.step(step)
            if text is None:
                continue
            _, args, expected = step
            command = f"pytest {args}".strip() if step[0] == "run" else f"git {replay.shown(args)}"
            out.append(text)
            if dump:
                print(f"\n##### Lesson {n}, step {i}: {command}\n{text}")
            for want in expected:
                if want not in text:
                    problems.append(f"Lesson {n}, step {i} ({command}): did not print {want!r}")
    log = replay.git("log --oneline --no-decorate")
    return "\n".join(out), problems, replay.files, log


IGNORED = re.compile(r"^(platform |rootdir: |plugins: )")


def normalise(line: str) -> str:
    line = re.sub(r"in \d+\.\d+s", "in N.NNs", line.rstrip())
    line = line.replace("\\", "/")
    return line.strip("= ").strip()


def shown_blocks() -> list[tuple[str, str]]:
    blocks = []
    pattern = re.compile(
        r'<figure class="code out[^"]*">\s*<figcaption>(.*?)</figcaption>\s*<pre>(.*?)</pre>', re.S)
    for page in sorted((ROOT / "lessons").glob("*.html")):
        for caption, pre in pattern.findall(page.read_text(encoding="utf-8")):
            caption = html.unescape(re.sub(r"<[^>]+>", "", caption)).strip()
            blocks.append((f"{page.name}: {caption}", html.unescape(pre)))
    return blocks


def compare_with_example(files: dict[str, str], log: str) -> list[str]:
    problems = []
    for name, content in {**files, HISTORY: log}.items():
        path = steps.FINISHED / name
        if not path.exists():
            problems.append(f"examples/cleaner/{name} is missing")
        elif path.read_bytes().decode("utf-8").replace("\r\n", "\n") != content:
            problems.append(f"examples/cleaner/{name} is not what the five lessons produce")
    return problems


def write_example(files: dict[str, str], log: str) -> None:
    for name, content in {**files, HISTORY: log}.items():
        path = steps.FINISHED / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")


def main(argv: list[str]) -> int:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        real, problems, files, log = replay_all(Path(tmp).resolve(), dump="--dump" in argv)

    if "--write-example" in argv:
        write_example(files, log)
        print("wrote examples/cleaner from the steps of the five lessons")

    problems += compare_with_example(files, log)
    real_lines = {normalise(line) for line in real.splitlines()}
    blocks = shown_blocks()
    for where, text in blocks:
        for line in text.splitlines():
            if not line.strip() or IGNORED.match(line):
                continue
            if normalise(line) not in real_lines:
                problems.append(f"NOT FOUND in a real run ({where}):\n    {line}")
    for p in problems:
        print(p)
    print(f"Replayed {len(steps.BUILDERS)} lessons and checked {len(blocks)} output blocks in lessons/: "
          f"{'OK' if not problems else str(len(problems)) + ' problem(s)'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
