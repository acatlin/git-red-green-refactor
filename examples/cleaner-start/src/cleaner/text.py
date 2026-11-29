"""Helpers for tidying text."""


def squish(text):
    """Trim a string and collapse each run of spaces inside it to one space."""
    return " ".join(text.split())
