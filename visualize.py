import os
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt
import joblib
from sklearn.metrics import roc_curve, auc
from models import create_labels

DB_PATH = "data/athletes.db"
MODEL_PATH = "model/logreg_model.joblib"

def plot_model_roc(storage_path=MODEL_PATH):
    # Φορτώνει το αποθηκευμένο μοντέλο
    storage = joblib.load(storage_path)

    features = storage["features"]
    scaler = storage["scaler"]
    model = storage["model"]
    test_idx = storage["test_index"]

    # Φόρτωση δεδομένων από βάση
    engine = create_engine(f"sqlite:///{DB_PATH}")
    df = pd.read_sql("SELECT * FROM athletes", engine)
    df = create_labels(df)

    # Επιλογή χαρακτηριστικών και ετικέτας
    X = df.reindex(columns=features).apply(pd.to_numeric, errors="coerce")
    y = df["high_intensity_ok"]

    # Χρησιμοποιούμε μόνο το test set
    X_eval = X.loc[test_idx]
    y_eval = y.loc[test_idx]
    print(f"Using test set of size {len(X_eval)} for ROC.")

    # Κανονικοποίηση (Z-score normalization)
    Xs = scaler.transform(X_eval)

    # Πιθανότητες για label=1
    probs_pos = model.predict_proba(Xs)[:, 1]

    # Υπολογισμός ROC & AUC
    fpr, tpr, _ = roc_curve(y_eval, probs_pos)
    roc_auc = auc(fpr, tpr)

    # Σχεδίαση γραφήματος
    os.makedirs("outputs", exist_ok=True)
    plt.figure(figsize=(6, 6))
    plt.plot(fpr, tpr, label=f"ROC curve (area = {roc_auc:.2f})")
    plt.plot([0, 1], [0, 1], "--")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC curve (test set)")
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig("outputs/roc_curve.png", dpi=150)
    plt.close()
    print("ROC curve saved to outputs/roc_curve.png")


if __name__ == "__main__":
    plot_model_roc()
