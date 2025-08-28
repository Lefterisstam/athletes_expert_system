# Athlete Training Recommendation System

In this project there is an expert system using rules and machine learning in order to provide training suggestions to athletes based on their personal features.

The app includes:
- Database with athletes and their feedback (`athletes.db`)
- Trained model with Logistic Regression in order to predict if an athlete is ready for high intensity exercise
- Expert rules + ML + feedback from athletes
- Visualized ROC curve for model evaluation

# How to use
```bash
python -m venv venv
venv\Scripts\activate (Windows)
source venv/bin/activate (macOS)
pip install -r requirements.txt

```bash
python app_run.py (Create DB, model training, make recommendations, visualize ROC curve)
python give_feedback.py (Give feedback for an athlete. You can do it many times)
python recommend.py (See new recommendations based on feedback)
---

## 🛠 Requirements

- Python 3.9+
- SQLite
- Python libraries: pandas, numpy, sqlalchemy, scikit-learn, matplotlib, joblib, faker
