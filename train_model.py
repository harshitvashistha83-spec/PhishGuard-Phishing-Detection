from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "phishing_sample.csv"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA)
    X = df.drop(columns=["label"])
    y = df["label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    model = RandomForestClassifier(
        n_estimators=160, max_depth=12, min_samples_leaf=2,
        class_weight="balanced", random_state=42
    )
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print("Evaluation on held-out synthetic test split")
    print("Accuracy :", round(accuracy_score(y_test, pred), 4))
    print("Precision:", round(precision_score(y_test, pred, zero_division=0), 4))
    print("Recall   :", round(recall_score(y_test, pred, zero_division=0), 4))
    print("F1-score :", round(f1_score(y_test, pred, zero_division=0), 4))
    print("\nConfusion matrix:\n", confusion_matrix(y_test, pred))
    print("\n", classification_report(y_test, pred, zero_division=0))
    joblib.dump(model, MODEL_DIR / "phishguard_model.joblib")
    print("Saved:", MODEL_DIR / "phishguard_model.joblib")

if __name__ == "__main__":
    main()
