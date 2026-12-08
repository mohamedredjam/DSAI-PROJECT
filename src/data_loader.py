from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "BTS_2025.csv"
INTERIM = ROOT / "data" / "interim"
PROCESSED = ROOT / "data" / "processed"


def load_raw(path: Path = RAW, **kwargs) -> pd.DataFrame:
    return pd.read_csv(path, low_memory=False, **kwargs)


def save_df(df: pd.DataFrame, name: str, folder: Path = INTERIM) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / name
    df.to_parquet(out, index=False) if name.endswith(".parquet") else df.to_csv(out, index=False)
    return out


def load_df(name: str, folder: Path = PROCESSED) -> pd.DataFrame:
    p = folder / name
    return pd.read_parquet(p) if name.endswith(".parquet") else pd.read_csv(p)
