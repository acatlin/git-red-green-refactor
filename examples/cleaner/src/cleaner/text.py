"""Helpers for tidying text."""


def squish(text):
    """Trim a string and collapse each run of spaces inside it to one space."""
    return " ".join(text.split())


def only_digits(text):
    """Keep the digits of a string and drop every other character."""
    digits = ""
    for character in text:
        if character.isdigit():
            digits = digits + character
    return digits


def surname_first(text):
    """Turn "Ada Lovelace" into "Lovelace, Ada"."""
    words = text.split()
    if len(words) == 1:
        return text
    first = " ".join(words[:-1])
    last = words[-1]
    return f"{last}, {first}"
