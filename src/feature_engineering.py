import pandas as pd


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # TODO: date parts, time-of-day buckets, route features, target (e.g. ArrDel15)
    return df
