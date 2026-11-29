import streamlit as st
import pandas as pd
import joblib

# Page ka basic setup
st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓")

st.title("🎓 Student Performance Predictor")
st.write(
    "Enter student details to identify whether a student may be **At Risk** of "
    "scoring below passing marks early, so teachers can offer timely support."
)

# Saved model load karna
@st.cache_resource
def load_model():
    return joblib.load("models/student_risk_model.joblib")

model = load_model()

# User inputs lene ke liye controls
st.subheader("Student Details")

studytime = st.selectbox(
    "Weekly Study Time",
    options=[1, 2, 3, 4],
    format_func=lambda x: {
        1: "1: Less than 2 hours",
        2: "2: 2 to 5 hours",
        3: "3: 5 to 10 hours",
        4: "4: More than 10 hours",
    }[x],
)

absences = st.number_input(
    "Number of Absences (0 - 93)",
    min_value=0,
    max_value=100,
    value=4,
    step=1,
)

failures = st.selectbox(
    "Past Class Failures",
    options=[0, 1, 2, 3, 4],
    format_func=lambda x: "4 or more" if x == 4 else str(x),
)

col1, col2 = st.columns(2)
with col1:
    g1 = st.slider("Period 1 Grade (G1, 0 - 20)", min_value=0, max_value=20, value=10)
with col2:
    g2 = st.slider("Period 2 Grade (G2, 0 - 20)", min_value=0, max_value=20, value=10)

# Prediction button
if st.button("Predict Risk Status"):
    input_df = pd.DataFrame(
        [
            {
                "studytime": studytime,
                "absences": absences,
                "failures": failures,
                "G1": g1,
                "G2": g2,
            }
        ]
    )

    prediction = model.predict(input_df)[0]
    risk_prob = model.predict_proba(input_df)[0][1] * 100

    st.markdown("---")
    if prediction == 1:
        st.error(f"⚠️ **At Risk** (Estimated Risk Probability: **{risk_prob:.1f}%**)")
        st.write("Suggested action: Early academic check-in, extra practice, or mentoring.")
    else:
        st.success(f"✅ **Not at Risk** (Estimated Risk Probability: **{risk_prob:.1f}%**)")
        st.write("Suggested action: Maintain current study routine and monitor periodic tests.")