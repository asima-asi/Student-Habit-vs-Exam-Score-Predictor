import streamlit as st
import pandas as pd
import joblib
model = joblib.load("model.pkl")
cols = joblib.load("columns.pkl")
defaults = joblib.load("defaults.pkl")
st.title("Student Habits Score Predictor")
study = st.slider("Study hours per day", 0.0, 10.0, 3.0)
sleep = st.slider("Sleep hours", 3.0, 10.0, 7.0)
social = st.slider("Social media hours", 0.0, 8.0, 2.0)
row = defaults.copy()
row["study_hours_per_day"] = study
row["sleep_hours"] = sleep
row["social_media_hours"] = social
row["screen_time"] = social + row["netflix_hours"]
row["study_sleep_ratio"] = study / sleep
row["study_minus_screen"] = study - row["screen_time"]
X_new = pd.DataFrame([row])[cols]
score = model.predict(X_new)[0]
st.metric("Predicted exam score", round(score, 1))
row2 = row.copy()
row2["sleep_hours"] = min(sleep + 1, 10)
row2["study_sleep_ratio"] = study / row2["sleep_hours"]
X2 = pd.DataFrame([row2])[cols]
gain = model.predict(X2)[0] - score
st.info(f"One more hour of sleep: {gain:+.1f} marks")
