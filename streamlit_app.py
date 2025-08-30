import streamlit as st
import requests

st.title("🩺 Lung Cancer Severity Predictor")

# List of features
feature_names = [
    'Age', 'Gender', 'Air Pollution', 'Alcohol use', 'Dust Allergy', 'OccuPational Hazards',
    'Genetic Risk', 'chronic Lung Disease', 'Balanced Diet', 'Obesity', 'Smoking',
    'Passive Smoker', 'Chest Pain', 'Coughing of Blood', 'Fatigue', 'Weight Loss',
    'Shortness of Breath', 'Wheezing', 'Swallowing Difficulty', 'Clubbing of Finger Nails',
    'Frequent Cold', 'Dry Cough', 'Snoring'
]

# Input form
with st.form("prediction_form"):
    user_inputs = {}
    user_inputs['Age'] = st.slider("Age", 1, 100, 40)
    user_inputs['Gender'] = st.selectbox("Gender", options=[0, 1], format_func=lambda x: "Male" if x == 1 else "Female")
    
    for feature in feature_names[2:]:  # Skip Age and Gender, already handled
        user_inputs[feature] = st.slider(feature, 0, 10, 5)

    submitted = st.form_submit_button("Predict Severity")

# Make prediction
if submitted:
    api_url = "http://localhost:5002/predict"
    try:
        response = requests.post(api_url, json=user_inputs)
        result = response.json()

        if "predicted_level" in result:
            level_map = {0: "Low", 1: "Medium", 2: "High"}
            level = result["predicted_level"]
            severity = level_map.get(level, "Unknown")
            st.success(f"🎯 Predicted Severity Level: {severity}")
        else:
            st.error(f"Error: {result.get('error', 'Unknown error')}")
    except Exception as e:
        st.error(f"Failed to contact API: {e}")
