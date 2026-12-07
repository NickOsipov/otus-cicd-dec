"""
Data module for the Streamlit app.
"""

import pandas as pd


def load_data() -> pd.DataFrame:
    """
    Load the data from the CSV file.

    Returns:
        pd.DataFrame: The loaded data.
    """
    return pd.read_csv(
        "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
    )
