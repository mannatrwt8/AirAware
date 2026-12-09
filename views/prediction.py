
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# -----------------------------------
# LOAD TRAINED MODEL
# -----------------------------------

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "AirAware_Model_Bundle.pkl"
)

@st.cache_resource
def load_model():
    bundle = joblib.load(MODEL_PATH)
    return bundle["model"], bundle["features"]

# -----------------------------------
# AQI CATEGORY
# -----------------------------------

def get_aqi_category(aqi):

    if aqi <= 50:
        return "Good", "Air quality is satisfactory."
    elif aqi <= 100:
        return "Satisfactory", "Minor breathing discomfort may occur in sensitive people."
    elif aqi <= 200:
        return "Moderate", "People with lung, asthma or heart conditions may experience discomfort."
    elif aqi <= 300:
        return "Poor", "Prolonged exposure may cause breathing discomfort."
    elif aqi <= 400:
        return "Very Poor", "Respiratory illness may occur with prolonged exposure."
    else:
        return "Severe", "Health effects may occur even in healthy people."

# -----------------------------------
# PREDICTION PAGE
# -----------------------------------

def show():

    st.title("AI Prediction Lab")
    st.write(
        "Predict the Air Quality Index (AQI) "
        "using pollutant concentration values."
    )

    try:
        model, features = load_model()

    except Exception as e:
        st.error("Unable to load the AirAware model.")
        st.write("Check that AirAware_Model_Bundle.pkl is in the main project folder.")
        st.exception(e)
        return

    st.subheader("Enter Pollutant Values")

    col1, col2 = st.columns(2)

    with col1:
        pm25 = st.number_input("PM2.5", min_value=0.0, value=30.0)
        pm10 = st.number_input("PM10", min_value=0.0, value=50.0)
        no2 = st.number_input("NO2", min_value=0.0, value=20.0)
        nox = st.number_input("NOx", min_value=0.0, value=30.0)

    with col2:
        nh3 = st.number_input("NH3", min_value=0.0, value=10.0)
        co = st.number_input("CO", min_value=0.0, value=1.0)
        so2 = st.number_input("SO2", min_value=0.0, value=10.0)
        o3 = st.number_input("O3", min_value=0.0, value=20.0)

    if st.button("Predict AQI", type="primary", use_container_width=True):

        input_values = {
            "PM2.5": pm25,
            "PM10": pm10,
            "NO2": no2,
            "NOx": nox,
            "NH3": nh3,
            "CO": co,
            "SO2": so2,
            "O3": o3
        }

        input_df = pd.DataFrame(
            [[input_values[feature] for feature in features]],
            columns=features
        )

        prediction = float(model.predict(input_df)[0])
        prediction = max(0, prediction)

        category, advice = get_aqi_category(prediction)

        st.divider()
        st.subheader("Prediction Results")

        st.metric(
            label="Predicted Air Quality Index",
            value=round(prediction, 2)
        )

        st.success(f"AQI Category: {category}")

        st.subheader("Health Insights")
        st.info(advice)

        st.caption(
            "Note: This is an estimated AQI prediction based on "
            "the trained historical dataset. It is not a live "
            "pollution reading or an official monitoring result."
        )

