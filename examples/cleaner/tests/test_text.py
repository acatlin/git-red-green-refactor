from cleaner.text import only_digits, squish, surname_first


def test_squish_trims_spaces_at_both_ends():
    assert squish("  Ada Lovelace  ") == "Ada Lovelace"


def test_squish_collapses_runs_of_spaces_inside():
    assert squish("Ada   Lovelace") == "Ada Lovelace"


def test_only_digits_removes_spaces():
    assert only_digits("555 0100") == "5550100"


def test_only_digits_removes_brackets_and_hyphens():
    assert only_digits("(212) 555-0100") == "2125550100"


def test_surname_first_puts_the_last_word_first():
    assert surname_first("Ada Lovelace") == "Lovelace, Ada"


def test_surname_first_leaves_a_single_name_as_it_is():
    assert surname_first("Plato") == "Plato"


def test_surname_first_keeps_middle_names_with_the_first_name():
    assert surname_first("Ada King Lovelace") == "Lovelace, Ada King"
