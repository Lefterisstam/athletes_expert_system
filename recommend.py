import joblib
import pandas as pd
from sqlalchemy import create_engine
from expert_rules import get_expert_recommendation
from feedback import feedback_summary

DB_PATH = "data/athletes.db"
MODEL_PATH = "model/logreg_model.joblib"

def predict_and_recommend_all(threshold=0.6):
    # Φορτώνουμε το αποθηκευμένο μοντέλο και τους αθλητές σε DataFrame από τη βάση
    storage = joblib.load(MODEL_PATH)
    model = storage["model"]
    scaler = storage["scaler"]
    features = storage["features"]

    engine = create_engine(f"sqlite:///{DB_PATH}")
    df = pd.read_sql("SELECT * FROM athletes", engine)  # όλα τα rows

    results = []

    # Παίρνει στο DataFrame μόνο τις κατάλληλες στήλες
    X = df.reindex(columns=features)
    # Μετατρέπουμε σε αριθμητικά, ό,τι δεν γίνεται numeric -> NaN
    X = X.apply(pd.to_numeric, errors='coerce').fillna(0)

    # Κανονικοποίηση (Z-score normalization)
    Xs = scaler.transform(X)

    # Bγάζουμε τις πιθανότητες για υψηλής έντασης προπόνηση
    try:
        pos_index = list(model.classes_).index(1)
    except ValueError:
        pos_index = 1

    probs = model.predict_proba(Xs)[:, pos_index]
    labels = (probs >= threshold).astype(int)

    summary = feedback_summary()

    # Για κάθε αθλητή συνθέτουμε το output
    for idx, row in df.iterrows():
        athlete = row.to_dict()
        athlete["avg_rating"] = summary.get(athlete["athlete_id"], None)
        prob = float(probs[idx])
        label = int(labels[idx])
        rec = get_expert_recommendation(athlete, prob, label)
        out = {
            "athlete_id": athlete.get("athlete_id"),
            "name": athlete.get("name"),
            "ml_prob": prob,
            "ml_label": label,
            "recommendation": rec,
            "avg_rating": athlete["avg_rating"]
        }
        results.append(out)

    return results

if __name__ == "__main__":
    import json
    all_res = predict_and_recommend_all(threshold=0.50)
    print(json.dumps(all_res, indent=2, ensure_ascii=False))
