"""Data-cleaning helpers, now living in a package.
"""

import re
import warnings

import pandas as pd


def rescale01(x):
    """Rescale a numeric column so its smallest value is 0 and its largest is 1."""
    if pd.api.types.is_bool_dtype(x) or not pd.api.types.is_numeric_dtype(x):
        raise TypeError("x must be a numeric column")
    low, high = x.min(), x.max()
    if low == high:
        middle = 0.5
        return x * 0.0 + middle  # every value is the same: all 0.5, missing kept
    return (x - low) / (high - low)


def _snake(name):
    """One name in lower-case snake_case."""
    name = name.lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")


def clean_names(names):
    """Turn messy column names into lower-case snake_case, no two the same."""
    bases = []
    cleaned = []
    for name in names:
        base = _snake(name)
        bases.append(base)
        n = bases.count(base)
        cleaned.append(base if n == 1 else f"{base}_{n}")
    return cleaned


def _to_numbers(x, digits, what):
    """Turn cleaned-up text into numbers, and warn about text that was not a number."""
    numbers = pd.to_numeric(digits, errors="coerce").astype("float64")
    n_unparsed = int(numbers.isna().sum() - x.isna().sum())
    if n_unparsed > 0:
        warnings.warn(f"{n_unparsed} value(s) could not be parsed as {what}", stacklevel=3)
    return numbers


def parse_money(x):
    """Convert a column of strings such as "$1,200.50" to numbers."""
    digits = x.str.replace(r"[$,]", "", regex=True)
    return _to_numbers(x, digits, "money")


def parse_percent(x):
    """Convert a column of strings such as "45%" to fractions such as 0.45."""
    digits = x.str.replace("%", "")
    percentages = _to_numbers(x, digits, "a percentage")
    return percentages / 100


def summarise_by(data, group, value):
    """Count rows and average one column within each group."""
    return data.groupby(group, as_index=False).agg(
        n=(value, "size"),
        mean=(value, "mean"),
    )
