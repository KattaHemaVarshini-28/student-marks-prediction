import streamlit as st
import requests

st.title("📊 Student Marks Predictor")

courses = st.number_input("Number of Courses", min_value=1, step=1)
study = st.number_input("Study Hours", min_value=0.0, step=0.5)

if st.button("Predict"):
    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json={
                "number_courses": int(courses),
                "time_study": float(study)
            }
        )

        if response.status_code == 200:
            result = response.json()``
            st.success(f"Predicted Marks: {result['predicted_marks']:.2f}")
        else:
            st.error(f"Error: {response.text}")

    except Exception as e:
        st.error(f"Connection error: {e}") 