from pathlib import Path
import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "model.joblib"


def predict(df: pd.DataFrame):
    model = joblib.load(MODEL_PATH)
    return model.predict(df)
