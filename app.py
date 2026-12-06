
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# -----------------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------------
st.set_page_config(
    page_title="AirAware | Air Quality Intelligence",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------
# 2. LOAD DATA AND MODEL
# -----------------------------------------
@st.cache_data
def load_data():
    data = pd.read_csv("AirAware_Cleaned_Backup.csv")
    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    return data

@st.cache_resource
def load_model():
    return joblib.load("AirAware_Model_Bundle (1).pkl")

try:
    df = load_data()
    bundle = load_model()
    model = bundle["model"]
    features = bundle["features"]
except Exception as e:
    st.error(f"Unable to load project files: {e}")
    st.stop()

# -----------------------------------------
# 3. AQI CATEGORY FUNCTION
# -----------------------------------------
def get_aqi_category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderately Polluted"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    return "Severe"

def get_aqi_advice(category):
    advice = {
        "Good": "Air quality is considered good. Enjoy normal outdoor activities.",
        "Satisfactory": "Generally acceptable air quality. Sensitive individuals should monitor symptoms.",
        "Moderately Polluted": "People with respiratory or heart conditions should consider limiting prolonged outdoor exertion.",
        "Poor": "Consider reducing prolonged outdoor exertion, especially if you are sensitive to air pollution.",
        "Very Poor": "Avoid prolonged outdoor exertion and follow local public-health guidance.",
        "Severe": "Minimize outdoor exposure and follow official health advisories."
    }
    return advice.get(category, "Follow local official air-quality guidance.")

# -----------------------------------------
# 4. SIDEBAR AND THEME
# -----------------------------------------
st.sidebar.markdown("# 🌍 AirAware")
st.sidebar.caption("AI-Powered Air Quality Intelligence")
st.sidebar.divider()

dark_mode = st.sidebar.toggle("🌙 Dark Mode", value=True)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Home",
        "📊 Dashboard",
        "🧪 Pollution Analysis",
        "🤖 AI Prediction",
        "❤️ Health Insights",
        "ℹ️ About AirAware"
    ]
)

st.sidebar.divider()

cities = sorted(df["City"].dropna().unique())

if not cities:
    st.error("No city information found in the dataset.")
    st.stop()

selected_city = st.sidebar.selectbox("📍 Select City", cities)

st.sidebar.divider()
st.sidebar.caption("📅 Dataset period: 2015–2020")
st.sidebar.caption("Built with Python, ML and Streamlit")

# -----------------------------------------
# 5. CUSTOM WEBSITE DESIGN
# -----------------------------------------
if dark_mode:
    background = "#0B1220"
    card = "#172337"
    text = "#F1F5F9"
    muted = "#A6B3C5"
    accent = "#2DD4BF"
    template = "plotly_dark"
else:
    background = "#F4F8F6"
    card = "#FFFFFF"
    text = "#172B25"
    muted = "#64748B"
    accent = "#159A75"
    template = "plotly_white"

st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {background};
        color: {text};
    }}

    [data-testid="stSidebar"] {{
        background-color: {card};
    }}

    [data-testid="stMetric"] {{
        background-color: {card};
        padding: 20px;
        border-radius: 14px;
        border: 1px solid {accent}33;
    }}

    h1, h2, h3 {{
        color: {text} !important;
    }}

    p, label, .stMarkdown {{
        color: {text};
    }}

    .hero {{
        background: linear-gradient(120deg, #064E3B, #0F766E, #164E63);
        padding: 38px;
        border-radius: 20px;
        color: white;
        margin-bottom: 25px;
    }}

    .hero h1 {{
        color: white !important;
        font-size: 42px;
    }}

    .hero p {{
        color: #D1FAE5 !important;
        font-size: 17px;
    }}

    .info-card {{
        background-color: {card};
        border: 1px solid {accent}44;
        padding: 22px;
        border-radius: 15px;
        min-height: 145px;
    }}

    .info-card h3 {{
        color: {accent} !important;
    }}

    .info-card p {{
        color: {muted} !important;
    }}

    div.stButton > button {{
        background-color: {accent};
        color: #071A16;
        border-radius: 10px;
        border: none;
        font-weight: bold;
        padding: 10px 22px;
    }}

    div.stButton > button:hover {{
        background-color: #5EEAD4;
        color: #071A16;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------------------
# 6. CITY DATA
# -----------------------------------------
city_data = df[df["City"] == selected_city].copy()
valid_aqi = pd.to_numeric(city_data["AQI"], errors="coerce").dropna()

# -----------------------------------------

# -----------------------------------------
# 7. HOME PAGE
# -----------------------------------------

if page == "🏠 Home":

    # HERO SECTION
    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #052E2B, #086F5B, #0F766E);
        padding: 65px 45px;
        border-radius: 25px;
        color: white;
        margin-bottom: 30px;
    ">
        <p style="color:#99F6E4; letter-spacing:3px; font-weight:700;">
            AIR QUALITY INTELLIGENCE PLATFORM
        </p>
        <h1 style="color:white; font-size:52px;">
            Breathe smarter.<br>Understand your air.
        </h1>
        <p style="font-size:18px; color:#D1FAE5;">
            Explore India's historical air quality.
            Understand pollution patterns.
            Discover the power of machine learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # INTRODUCTION
    st.markdown("## Welcome to AirAware")

    st.write(
        "AirAware is an AI-powered air quality and health "
        "risk intelligence project. It combines historical "
        "air pollution data, data analytics and machine learning "
        "to make air quality information easier to understand."
    )

    st.divider()

    # WHY AIR AWARE
    st.markdown("## Why AirAware?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🌍 Understand")
        st.write(
            "Learn about air quality and the effects "
            "of different pollutants."
        )

    with col2:
        st.markdown("### 📊 Analyze")
        st.write(
            "Explore historical AQI data and compare "
            "pollution levels across cities."
        )

    with col3:
        st.markdown("### 🤖 Estimate")
        st.write(
            "Use machine learning to estimate AQI "
            "from pollutant readings."
        )

    st.divider()

    # HOW IT WORKS
    st.markdown("## How does AirAware work?")

    steps = [
        ("01", "Data Collection", "Historical air quality dataset."),
        ("02", "Data Cleaning", "Prepare and process the dataset."),
        ("03", "Data Analysis", "Study AQI and pollutant patterns."),
        ("04", "Machine Learning", "Use the trained prediction model."),
        ("05", "AQI Estimation", "Estimate AQI using pollutant readings.")
    ]

    for number, heading, description in steps:
        with st.container(border=True):
            st.markdown(f"### {number} — {heading}")
            st.write(description)

    st.divider()

    # EXPLORE FEATURES
    st.markdown("## Explore AirAware")

    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Dashboard",
        "🧪 Pollution Analysis",
        "🤖 AI Prediction",
        "❤️ Health Insights"
    ])

    with tab1:
        st.write(
            "Explore historical AQI trends, average AQI "
            "and city-level air quality."
        )

    with tab2:
        st.write(
            "Understand pollutant levels and compare "
            "air quality across Indian cities."
        )

    with tab3:
        st.write(
            "Enter pollutant values and get an experimental "
            "AQI estimate from the trained ML model."
        )

    with tab4:
        st.write(
            "Understand AQI categories and general "
            "health-related guidance."
        )

    st.divider()

    # TECHNOLOGY
    st.markdown("## Technology Behind AirAware")

    st.write(
        "🐍 Python  |  🐼 Pandas  |  🔢 NumPy  |  "
        "📈 Plotly  |  🤖 Scikit-learn  |  "
        "⚙️ Joblib  |  🌐 Streamlit"
    )

    st.info(
        "Dataset coverage: Historical Indian air quality data, "
        "2015–2020. This project does not provide live AQI readings."
    )

    # FINAL SECTION
    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #052E2B, #086F5B);
        padding: 35px;
        border-radius: 20px;
        text-align: center;
        color: white;
    ">
        <h2 style="color:white;">
            Understand the air. Explore the data.
        </h2>
        <p style="color:#CCFBF1;">
            Welcome to AirAware — where data meets environmental awareness.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "AirAware is an educational project based on historical "
        "2015–2020 data. It does not provide live AQI readings, "
        "official CPCB measurements or medical diagnosis."
    )

# 8. DASHBOARD PAGE
# -----------------------------------------
elif page == "📊 Dashboard":

    st.title("📊 Air Quality Dashboard")
    st.caption(f"Historical air quality overview for {selected_city}")

    if valid_aqi.empty:
        st.warning("No valid AQI data available for this city.")
    else:
        avg_aqi = valid_aqi.mean()
        max_aqi = valid_aqi.max()
        min_aqi = valid_aqi.min()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Average AQI", round(avg_aqi, 2))
        col2.metric("Maximum AQI", round(max_aqi, 2))
        col3.metric("Minimum AQI", round(min_aqi, 2))
        col4.metric("Records", len(valid_aqi))

        st.divider()
        st.subheader("📈 Historical AQI Trend")

        daily_aqi = (
            city_data.groupby("Date")["AQI"]
            .mean()
            .reset_index()
            .dropna()
            .sort_values("Date")
        )

        if not daily_aqi.empty:
            fig = px.line(
                daily_aqi,
                x="Date",
                y="AQI",
                title=f"AQI Trend in {selected_city}",
                markers=True
            )
            fig.update_layout(template=template)
            st.plotly_chart(fig, use_container_width=True)

        category = get_aqi_category(avg_aqi)
        st.info(f"Average AQI category: **{category}**")

# -----------------------------------------
# 9. POLLUTION ANALYSIS PAGE
# -----------------------------------------
elif page == "🧪 Pollution Analysis":

    st.title("🧪 Pollution Analysis")
    st.write(f"Explore pollutant levels in **{selected_city}**.")

    available_pollutants = [
        feature for feature in features
        if feature in city_data.columns
    ]

    if available_pollutants:
        pollutant_data = (
            city_data[available_pollutants]
            .apply(pd.to_numeric, errors="coerce")
            .mean()
            .reset_index()
        )

        pollutant_data.columns = ["Pollutant", "Average Level"]
        pollutant_data = pollutant_data.dropna()

        fig = px.bar(
            pollutant_data,
            x="Pollutant",
            y="Average Level",
            color="Average Level",
            title="Average Pollutant Levels",
            text_auto=".2f"
        )

        fig.update_layout(template=template)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Pollutant Data Table")
        st.dataframe(pollutant_data, use_container_width=True)

    else:
        st.warning("No matching pollutant columns were found.")

    st.divider()
    st.subheader("Compare Cities by Average AQI")

    city_comparison = (
        df.groupby("City")["AQI"]
        .mean()
        .dropna()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig2 = px.bar(
        city_comparison,
        x="City",
        y="AQI",
        title="Average AQI Across Cities"
    )
    fig2.update_layout(template=template)
    st.plotly_chart(fig2, use_container_width=True)

# -----------------------------------------
# 10. AI PREDICTION PAGE
# -----------------------------------------
elif page == "🤖 AI Prediction":

    st.title("🤖 AI-Based AQI Prediction")

    st.write(
        "Enter pollutant readings below to estimate AQI "
        "using the trained machine-learning model."
    )

    user_input = {}

    col1, col2 = st.columns(2)

    for i, feature in enumerate(features):
        try:
            default_value = float(
                pd.to_numeric(df[feature], errors="coerce").median()
            )
            if pd.isna(default_value):
                default_value = 0.0
        except Exception:
            default_value = 0.0

        with (col1 if i % 2 == 0 else col2):
            user_input[feature] = st.number_input(
                f"{feature}",
                min_value=0.0,
                value=max(0.0, default_value),
                step=0.1,
                key=f"prediction_{feature}"
            )

    if st.button("🚀 Predict Air Quality", use_container_width=True):

        input_df = pd.DataFrame([user_input], columns=features)

        try:
            predicted_aqi = float(model.predict(input_df)[0])

            if predicted_aqi < 0 or predicted_aqi > 500:
                st.warning(
                    "The estimate is outside the Indian AQI scale. "
                    "Please review the input readings."
                )
            else:
                category = get_aqi_category(predicted_aqi)

                st.success("AQI estimation completed!")

                col1, col2 = st.columns(2)

                col1.metric("Estimated AQI", round(predicted_aqi, 2))
                col2.metric("AQI Category", category)

                st.info(get_aqi_advice(category))

        except Exception as e:
            st.error(f"Prediction could not be completed: {e}")

# -----------------------------------------
# 11. HEALTH INSIGHTS PAGE
# -----------------------------------------
elif page == "❤️ Health Insights":

    st.title("❤️ Air Quality & Health Insights")

    st.write(
        "Air pollution can affect people differently. "
        "These general suggestions help explain AQI categories."
    )

    health_data = [
        ("Good", "0–50", "Air quality is considered good."),
        ("Satisfactory", "51–100", "Generally acceptable; sensitive people should monitor symptoms."),
        ("Moderately Polluted", "101–200", "Sensitive individuals may experience discomfort."),
        ("Poor", "201–300", "Reduce prolonged outdoor exertion."),
        ("Very Poor", "301–400", "Avoid prolonged outdoor exertion."),
        ("Severe", "401–500", "Minimize outdoor exposure and follow official guidance.")
    ]

    for category, scale, advice in health_data:
        with st.expander(f"{category} | AQI {scale}"):
            st.write(advice)

    st.warning(
        "This section provides general educational information, "
        "not medical diagnosis or personalized medical advice."
    )

# -----------------------------------------
# 12. ABOUT PAGE
# -----------------------------------------
elif page == "ℹ️ About AirAware":

    st.title("ℹ️ About AirAware")

    st.markdown(
        """
        ### 🌍 AI-Powered Air Quality & Health Risk Intelligence System

        **AirAware** is a student data analytics and machine-learning project
        designed to explore historical air quality data in Indian cities.

        ### Project objectives
        - Explore historical AQI patterns.
        - Analyze major air pollutants.
        - Compare air quality across cities.
        - Estimate AQI using a trained machine-learning model.
        - Present general health information related to air quality.

        ### Technologies used
        - Python
        - Pandas and NumPy
        - Plotly
        - Scikit-learn
        - Joblib
        - Streamlit

        ### Dataset
        The current project dataset covers historical observations from
        **2015 to 2020**.

        ### Important limitations
        - This is historical data, not a live air-quality monitoring service.
        - Model predictions are experimental estimates, not official CPCB readings.
        - The model does not forecast future AQI.
        - Health information is general guidance, not medical advice.
        """
    )

# -----------------------------------------
# 13. FOOTER
# -----------------------------------------
st.divider()

st.caption(
    "🌍 AirAware | AI-Powered Air Quality & Health Risk Intelligence System "
    "| Educational project using historical data (2015–2020)."
)
