from feedback import add_feedback
from recommend import predict_and_recommend_all


recs = predict_and_recommend_all()
for i, r in enumerate(recs[:600]):  
    print(f"{i+1}. {r['name']} - Πρόταση: {r['recommendation']['program']}")

athlete_num = int(input("Διάλεξε αθλητή (1-600) για feedback: "))
athlete_id = recs[athlete_num-1]['athlete_id']

rating = int(input("Δώσε βαθμολογία 1-5: "))
notes = input("Προαιρετικά σχόλια: ")

add_feedback(athlete_id, rating, notes)
print("Feedback προστέθηκε!")