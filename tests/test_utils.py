import pandas as pd

from src.data import load_data


def test_load_data_returns_dataframe():
    df = load_data()

    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_load_data_has_required_columns():
    df = load_data()

    # колонки, которые использует app.py
    assert {"total_bill", "tip", "smoker"}.issubset(df.columns)
