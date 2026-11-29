import pandas as pd

from cleaner.clean import summarise_by


def test_summarise_by_counts_a_row_whose_value_is_missing():
    scores = pd.DataFrame({
        "team": ["a", "a", "b"],
        "score": [1.0, None, 3.0],
    })
    assert summarise_by(scores, "team", "score")["n"].tolist() == [2, 1]
