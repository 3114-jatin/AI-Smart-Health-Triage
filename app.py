
import streamlit as st
from predictor import predict_risk
from triage import triage_level
from utils import symptom_analysis

st.set_page_config(page_title="AI Smart Health Triage", layout="wide")

st.title("🧠 AI Smart Health Triage & Risk Predictor")

st.write(
    "This prototype analyzes symptoms and vitals to estimate potential health risk "
    "and triage urgency. It is designed as a HealthTech innovation prototype."
)

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 10, 100, 30)
    bmi = st.slider("BMI", 10.0, 40.0, 22.0)
    bp = st.slider("Blood Pressure", 80, 180, 120)
    cholesterol = st.slider("Cholesterol", 100, 300, 180)

with col2:
    heart_rate = st.slider("Heart Rate", 40, 160, 75)
    oxygen = st.slider("Oxygen Saturation (%)", 80, 100, 97)
    temperature = st.slider("Body Temperature (°C)", 34.0, 41.0, 36.8)

symptoms = st.text_input("Enter symptoms (comma separated)", "fever, headache")

if st.button("Analyze Health Status"):

    risk = predict_risk(age, bmi, bp, cholesterol)
    triage = triage_level(heart_rate, oxygen, temperature)
    analysis = symptom_analysis(symptoms)

    st.subheader("Predicted Health Risk")
    st.success(risk)

    st.subheader("Emergency Triage Level")
    st.warning(triage)

    st.subheader("Symptom Insights")
    st.info(analysis)

st.sidebar.title("About Project")
st.sidebar.write(
    "AI Smart Health Triage Prototype built for HealthTech coding rounds. "
    "Demonstrates AI risk prediction, symptom analysis and triage scoring."
)
