
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# Page configuration
st.set_page_config(
    page_title="AirAware Dashboard",
    page_icon="🌍",
    layout="wide"
)

# Load dataset and model
df = pd.read_csv('/content/AirAware_Cleaned_Backup.csv')
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

bundle = joblib.load('/content/AirAware_Model_Bundle.pkl')

model = bundle['model']
features = bundle['features']

# Dashboard heading
st.title("🌍 AirAware")
st.subheader(
    "AI-Powered Air Quality & Health Risk Intelligence System"
)

st.info("Historical India Air Quality Dataset: 2015–2020")

# Sidebar
st.sidebar.title("AirAware Navigation")

selected_city = st.sidebar.selectbox(
    "Choose Your City",
    sorted(df['City'].dropna().unique())
)

city_data = df[df['City'] == selected_city].copy()

# AQI Overview
st.header(f"Air Quality Overview – {selected_city}")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average AQI",
    round(city_data['AQI'].mean(), 2)
)

col2.metric(
    "Maximum AQI",
    round(city_data['AQI'].max(), 2)
)

col3.metric(
    "Minimum AQI",
    round(city_data['AQI'].min(), 2)
)

# AQI Trend
st.subheader("📈 AQI Trend")

daily_aqi = (
    city_data.groupby('Date')['AQI']
    .mean()
    .reset_index()
    .sort_values('Date')
)

fig = px.line(
    daily_aqi,
    x='Date',
    y='AQI',
    title=f"Daily AQI Trend – {selected_city}"
)

st.plotly_chart(fig, use_container_width=True)

# Pollutant Analysis
st.subheader("🧪 Pollutant Analysis")

available_pollutants = [
    col for col in features if col in city_data.columns
]

pollutant_data = (
    city_data[available_pollutants]
    .mean()
    .reset_index()
)

pollutant_data.columns = ['Pollutant', 'Average Level']

fig2 = px.bar(
    pollutant_data,
    x='Pollutant',
    y='Average Level',
    title=f"Average Pollutant Levels – {selected_city}"
)

st.plotly_chart(fig2, use_container_width=True)

# AI Prediction
st.header("🤖 AI-Based AQI Prediction")

st.write(
    "Enter pollutant readings to estimate the AQI."
)

user_input = {}

for feature in features:
    default_value = float(df[feature].median())

    user_input[feature] = st.number_input(
        f"Enter {feature}",
        min_value=0.0,
        value=max(0.0, default_value),
        step=1.0
    )

if st.button("Predict AQI"):

    input_df = pd.DataFrame([user_input])

    predicted_aqi = float(model.predict(input_df)[0])

    if predicted_aqi < 0 or predicted_aqi > 500:
        st.warning(
            "Prediction is outside the Indian AQI scale. "
            "Please review your input values."
        )

    else:
        if predicted_aqi <= 50:
            category = "Good"
        elif predicted_aqi <= 100:
            category = "Satisfactory"
        elif predicted_aqi <= 200:
            category = "Moderately Polluted"
        elif predicted_aqi <= 300:
            category = "Poor"
        elif predicted_aqi <= 400:
            category = "Very Poor"
        else:
            category = "Severe"

        st.success("AQI Estimation Completed!")

        st.metric(
            "Estimated AQI",
            round(predicted_aqi, 2)
        )

        st.subheader(f"AQI Category: {category}")

st.caption(
    "AirAware uses historical data. Estimates are experimental "
    "and are not official CPCB readings or medical advice."
)
