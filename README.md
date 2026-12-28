
# Student Habits vs Exam Score Predictor
Predicts a student's exam score from daily habits.

## Screenshot
<img width="1386" height="791" alt="image" src="https://github.com/user-attachments/assets/f9a57855-8ae9-4835-a0b3-fc06d3a7121f" />

## Dataset
Kaggle: Student Habits vs Academic Performance

## Method
Cleaning, EDA, then Linear Regression vs Random Forest
vs Gradient Boosting with 5-fold cross-validation.

## Results
| Model | MAE | RMSE | R2 |
|-------|-----|------|----|
| Linear Regression | 4.172 | 5.121 | 0.898 |
| Random Forest | 4.924 | 6.075 | 0.856 |
| Gradient Boosting | 4.560 | 5.548 | 0.880 |

## How to Run
pip install streamlit pandas scikit-learn joblib
streamlit run app.py

## Limitations
Small dataset; correlation is not causation.
