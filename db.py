import sqlite3, os, random
from faker import Faker

# Αποθηκεύουμε τη βάση δεδομένων στο φάκελο data
DB_PATH = "data/athletes.db"
fake = Faker()

# Δημιουργούμε τον φάκελο data αν δεν υπάρχει και αποτρέπουμε σφάλμα στην περίπτωση που υπάρχει ήδη ο φάκελος
os.makedirs("data", exist_ok=True)

# Συνδεόμαστε στη βάση δεδομένων
conn = sqlite3.connect(DB_PATH)

# Φτιάχνουμε cursor για να εκτελέσουμε εντολές SQL
c = conn.cursor()

# Δημιουργούμε τους δύο πίνακες μας. Ο ένας για τους αθλητές, ο άλλος για την ανάδραση
c.execute("""
CREATE TABLE IF NOT EXISTS athletes (
    athlete_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    gender TEXT,
    weight_kg REAL,
    height_cm REAL,
    experience_years REAL,
    weekly_hours REAL,
    max_squat_kg REAL,
    max_bench_kg REAL,
    injury_history INTEGER -- 0 or 1
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS feedback (
    fb_id INTEGER PRIMARY KEY AUTOINCREMENT,
    athlete_id INTEGER,
    date TEXT,
    rating INTEGER,        -- 1..5
    notes TEXT,
    FOREIGN KEY (athlete_id) REFERENCES athletes (athlete_id)
)
""")

# Δημιουργούμε ένα δείγμα από δεδομένα και στη συνέχεια τα εισάγουμε στον πίνακα athletes
for i in range(200):
    name = fake.first_name()
    age = random.randint(18, 40)
    gender = random.choice(["M", "F"])
    weight_kg = random.randint(55, 100)
    height_cm = random.randint(160, 195)
    experience_years = random.randint(0, 15)
    weekly_hours = random.randint(2, 10)
    max_squat_kg = int(weight_kg * random.uniform(1.0, 2.0))
    max_bench_kg = int(weight_kg * random.uniform(0.5, 1.5))
    injury_history = random.choice([0, 1])

    c.execute("""
    INSERT INTO athletes (name, age, gender, weight_kg, height_cm, experience_years, weekly_hours, max_squat_kg, max_bench_kg, injury_history)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, age, gender, weight_kg, height_cm, experience_years, weekly_hours, max_squat_kg, max_bench_kg, injury_history))


conn.commit()
conn.close()
print("Database created at", DB_PATH)