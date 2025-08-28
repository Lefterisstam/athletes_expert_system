import pandas as pd
from sqlalchemy import create_engine
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, roc_auc_score
import joblib
import numpy as np


DB_PATH = "data/athletes.db"
MODEL_PATH = "model/logreg_model.joblib"

# Σύνδεση στη βάση δεδομένων και ανάγνωση των δεδομένων σε DataFrame
def load_data():
    engine = create_engine(f"sqlite:///{DB_PATH}")
    df = pd.read_sql("SELECT * FROM athletes", engine)
    return df

def create_labels(df):
    # Δημιουργούμε ετικέτα για να δούμε αν ένας αθλητής είναι ικανός για πρόγραμμα υψηλής έντασης
    cond = (
        (df["experience_years"] >= 4) &
        (df["weekly_hours"] >= 5) &
        (df["injury_history"] == 0) &
        (df["max_squat_kg"] >= (df["weight_kg"] * 1.5))
    )
    # Μετατρέπουμε το True/False σε 1/0 και δημιουργούμε ένα νέο column
    df["high_intensity_ok"] = cond.astype(int)
    return df

# Παίρνει χαρακτηριστικά των αθλητών για να προβλέψει την ετικέτα
def train_model(df):
    features = ["age", "weight_kg", "height_cm", "experience_years", "weekly_hours", "max_squat_kg", "max_bench_kg", "injury_history"]
    # Πίνακας εισόδου
    X = df[features].fillna(0)
    # Έξοδος δηλαδή high_intensity_ok(0 ή 1)
    y = df["high_intensity_ok"]
    # Διαχωρισμός δεδομένων σε train(εκπαίδευση) και test(αξιολόγηση) όπου το test γίνεται για 25% των δεδομένων και train για 75%
    indices = np.arange(len(X))
    X_train, X_test, y_train, y_test, train_idx, test_idx = train_test_split(X, y, indices, test_size=0.25, random_state=42)
    # Κανονικοποίηση χαρακτηριστικών(Z-score normalization) για να δίνεται ίση βαρύτητα σε κάθε χαρακτηριστικό
    # Ο μαθηματικός τύπος είναι z = (x - mean)/std, όπου mean = μέσος όρος, std = τυπική απόκλιση 
    scaler = StandardScaler()
    # Μαθαίνει mean/std
    X_train_s = scaler.fit_transform(X_train)
    # Εφαρμόζεται το ίδιο και για το test
    X_test_s = scaler.transform(X_test)

    # Εκπαίδευση με Logistic Regression για να βρει τις σχέσεις μεταξύ χαρακτηριστικών και ετικέτας στο train. Δυαδική ταξινόμηση με απόφαση 0(<0.5) ή 1(=>0.5)
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train_s, y_train)
    
    
    # Βρίσκει την πιθανότητα και κρατάμε μόνο τη στήλη 1 που περιέχει την πιθανότητα να είναι έτοιμος ένας αθλητής
    probs = model.predict_proba(X_test_s)[:,1]
    # Προβλέπει 0 ή 1 για κάθε test παράδειγμα με threshold = 0.6 έτσι ώστε να μειωθούν οι θετικά λανθασμένες προβλέψεις
    preds = (probs >= 0.6).astype(int)
    # Εκτυπώνουμε μέτρα απόδοσης του μοντέλου μας
    print(classification_report(y_test, preds))
    print("ROC AUC:", roc_auc_score(y_test, probs))

    # Δημιουργούμε φάκελο model όπου αποθηκεύεται το μοντέλο, ο scaler και τα χαρακτηριστικά έτσι ώστε να μη χρειάζεται να ξαναεκπαιδεύσουμε το μοντέλο για νέους αθλητές
    import os
    os.makedirs("model", exist_ok=True)
    joblib.dump({"model": model, "scaler": scaler, "features": features, "test_index": test_idx}, MODEL_PATH)
    print("Saved model to", MODEL_PATH)
    return model, scaler, features

# Φορτώνει τη βάση δεδομένων, δημιουργεί τις ετικέτες και εκπαιδεύει το μοντέλο
if __name__ == "__main__":
    df = load_data()
    df = create_labels(df)
    model, scaler, features = train_model(df)
