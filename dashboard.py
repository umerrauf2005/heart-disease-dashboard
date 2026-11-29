"""Dashboard pages: dataset overview, trends and a simulated risk prediction.

NOTE: model training is not required at this stage, so the prediction is
simulated with a simple rule. The interface is ready for a real model later.
"""

import numpy as np
import pandas as pd
import streamlit as st

RISK_FACTORS = {
    "Typical Angina": 10,
    "Atypical Angina": 6,
    "Non-anginal Pain": 3,
    "Asymptomatic": 0,
}


@st.cache_data
def load_sample_data():
    """Return a small dummy sample of the heart disease dataset."""
    np.random.seed(42)
    n = 200
    return pd.DataFrame(
        {
            "Age": np.random.randint(25, 80, n),
            "Sex": np.random.choice(["Male", "Female"], n),
            "Resting Blood Pressure": np.random.randint(90, 180, n),
            "Cholesterol": np.random.randint(150, 350, n),
            "Max Heart Rate": np.random.randint(90, 200, n),
            "Heart Disease": np.random.choice(["Yes", "No"], n),
        }
    )


def overview_page():
    """Show the dataset overview with sample records and summary statistics."""
    st.subheader("Dataset Overview")
    st.write(
        "Sample records from the Heart Disease dataset "
        "(UCI / Kaggle). Dummy data is used until model training."
    )
    df = load_sample_data()

    st.dataframe(df.head(10), width="stretch")

    col1, col2 = st.columns(2)
    with col1:
        st.write("**Summary statistics**")
        st.dataframe(df.describe(), width="stretch")
    with col2:
        st.write("**Heart disease cases in sample**")
        st.bar_chart(df["Heart Disease"].value_counts())

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Records", len(df))
    c2.metric("Average Age", f"{df['Age'].mean():.0f} years")
    c3.metric("Average Cholesterol", f"{df['Cholesterol'].mean():.0f} mg/dl")


def trends_page():
    """Show simple charts and trends from the sample data."""
    st.subheader("Data Trends")
    df = load_sample_data()

    st.write("**Cholesterol & Max Heart Rate (first 50 patients)**")
    st.line_chart(df[["Cholesterol", "Max Heart Rate"]].head(50))

    st.write("**Resting Blood Pressure distribution**")
    st.bar_chart(df["Resting Blood Pressure"].value_counts().sort_index())


def prediction_page():
    """Show the risk prediction form with a simulated prediction."""
    st.subheader("Heart Disease Risk Prediction")
    st.write(
        "Enter patient details below. The prediction is simulated for now "
        "-- a trained model will be added in the final project."
    )

    col1, col2 = st.columns(2)
    with col1:
        age = st.slider("Age", 18, 90, 45)
        sex = st.radio("Sex", ["Male", "Female"])
        chest_pain = st.selectbox(
            "Chest Pain Type",
            ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"],
        )
    with col2:
        cholesterol = st.slider("Cholesterol (mg/dl)", 100, 400, 200)
        blood_pressure = st.slider("Resting Blood Pressure (mm Hg)", 80, 200, 120)
        max_heart_rate = st.slider("Max Heart Rate (bpm)", 60, 220, 150)

    if st.button("Predict Risk", width="stretch"):
        probability = simulate_prediction(
            age, sex, chest_pain, cholesterol, blood_pressure, max_heart_rate
        )
        show_prediction_result(probability)


def simulate_prediction(age, sex, chest_pain, cholesterol, blood_pressure, max_heart_rate):
    """Return a simulated heart-disease probability (0-100)."""
    risk = (age - 25) * 0.8
    risk += (cholesterol - 150) * 0.15
    risk += (blood_pressure - 90) * 0.2
    risk -= (max_heart_rate - 60) * 0.25
    risk += 8 if sex == "Male" else 0
    risk += RISK_FACTORS[chest_pain]
    return min(95, max(5, risk))


def show_prediction_result(probability):
    """Display the prediction result with colour, progress bar and advice."""
    st.progress(int(probability))
    if probability > 60:
        st.error(f"High risk -- estimated probability: {probability:.0f}%")
        st.write("Advice: Please consult a doctor for a full medical check-up.")
    elif probability > 30:
        st.warning(f"Moderate risk -- estimated probability: {probability:.0f}%")
        st.write("Advice: Improve diet and exercise, and monitor regularly.")
    else:
        st.success(f"Low risk -- estimated probability: {probability:.0f}%")
        st.write("Advice: Keep maintaining a healthy lifestyle!")


def about_page():
    """Show information about the project."""
    st.subheader("About this Project")
    st.write(
        """
        **Heart Disease Risk Prediction** is a machine learning project that
        predicts the risk of heart disease from patient health measurements.

        - **Problem type:** Classification
        - **Dataset:** UCI Heart Disease / Kaggle (publicly available)
        - **Goal:** Explore the data (EDA), train a model and serve
          predictions through this dashboard.

        This is the initial dashboard for Assignment #2. Login, signup,
        database connectivity and the dashboard interface are functional.
        """
    )
