from pathlib import Path
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

from src.data_loader import load_df

MODELS = Path(__file__).resolve().parents[1] / "models"
TARGET = "ArrDel15"  # adjust to your target column


def main():
    df = load_df("features.parquet")
    X, y = df.drop(columns=[TARGET]), df[TARGET]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=42)
    model.fit(X_tr, y_tr)
    print(classification_report(y_te, model.predict(X_te)))
    MODELS.mkdir(exist_ok=True)
    joblib.dump(model, MODELS / "model.joblib")


if __name__ == "__main__":
    main()
