import pandas as pd


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df.drop_duplicates()
    df.columns = [c.strip() for c in df.columns]
    # TODO: handle cancelled/diverted flights, missing values, dtypes
    return df
