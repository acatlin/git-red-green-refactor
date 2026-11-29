from cleaner.text import squish


def test_squish_trims_spaces_at_both_ends():
    assert squish("  Ada Lovelace  ") == "Ada Lovelace"


def test_squish_collapses_runs_of_spaces_inside():
    assert squish("Ada   Lovelace") == "Ada Lovelace"
