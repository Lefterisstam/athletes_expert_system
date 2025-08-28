import sqlite3
from datetime import datetime

DB_PATH = "data/athletes.db"

# Ανατροφοδότηση από τον αθλητή
def add_feedback(athlete_id, rating, notes=""):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    INSERT INTO feedback (athlete_id, date, rating, notes)
    VALUES (?, ?, ?, ?)
    """, (athlete_id, datetime.utcnow().isoformat(), rating, notes))
    conn.commit()
    conn.close()
    print("Feedback saved.")

def load_feedback():
    # Διαβάζει όλα τα feedback από τη βάση δεδομένων
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM feedback")
    rows = c.fetchall()
    conn.close()
    # Μετατρέπουμε σε λίστα λεξικών
    feedback_list = []
    for r in rows:
        feedback_list.append({
            "fb_id": r[0],
            "athlete_id": r[1],
            "date": r[2],
            "rating": r[3],
            "notes": r[4]
        })
    return feedback_list

def feedback_summary():
    # Υπολογίζει μέση βαθμολογία ανά αθλητή
    feedback = load_feedback()
    if not feedback:
        return {}
    summary = {}
    for fb in feedback:
        aid = fb["athlete_id"]
        summary.setdefault(aid, []).append(fb["rating"])
    
    for aid in summary:
        summary[aid] = sum(summary[aid]) / len(summary[aid])
    return summary



