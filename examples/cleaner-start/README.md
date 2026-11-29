# cleaner (where the course starts)

The package that [Commit on Green](https://acatlin.github.io/git-red-green-refactor/) starts from. It is the package as it stands at the end of [Red, Green, Refactor in Python](https://acatlin.github.io/python-red-green-refactor/): seven small data-cleaning functions and their 22 tests. If you still have your own copy from that course, use yours.

To use this one, copy the folder to somewhere of your own, **outside any git repository**, and rename it `cleaner`. (Lesson 1 turns the folder into a repository of its own, and a repository inside another one causes confusion.) Leave this README behind when you copy; the lesson pages assume the folder holds only `pyproject.toml`, `src/` and `tests/`.

Open a terminal in the folder and make a virtual environment.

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

You should see `22 passed`. Now start [Lesson 1](https://acatlin.github.io/git-red-green-refactor/lessons/0001-a-green-baseline.html).
