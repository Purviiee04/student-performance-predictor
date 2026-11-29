# Student Performance Predictor

A Streamlit web application that predicts whether a student is **At Risk** of scoring below passing marks early based on study habits, past failures, absences, and interim grades, helping educators offer timely support.

## Live Demo
- **Streamlit App:** `https://student-performance-predictor-hepkoxqzpxwsdj6ogj2q7r.streamlit.app/`[cite: 9]

## Tech Stack
- **Python**
- **Streamlit** (Web UI)
- **Pandas** (Data handling & preprocessing)
- **Scikit-learn** (Model training & evaluation)
- **Joblib** (Model serialization)

## Project Structure
```text
student-performance-predictor/
├── app.py                  # Streamlit application
├── eda_cleaning.ipynb      # Exploratory Data Analysis, cleaning & modeling
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignored files
├── data/                   # Dataset files
└── models/                 # Saved ML model (.joblib)