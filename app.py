
import streamlit as st
import pandas as pd
from pathlib import Path

from views.data_loader import (
    load_air_quality_data,
    get_available_cities
)

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AirAware | Understand Your Air",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. LOAD CUSTOM CSS
# ==========================================

css_path = Path("assets/style.css")

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

# ==========================================
# 3. SESSION STATE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "Home"

# ==========================================
# 4. LOAD DATASET
# ==========================================

df = load_air_quality_data()

# ==========================================
# 5. HEADER
# ==========================================

st.markdown("""
<div style="
display:flex;
justify-content:space-between;
align-items:center;
padding:15px 0 25px 0;
">

<div style="
font-size:30px;
font-weight:800;
color:#123d32;
">
🌿 AirAware
</div>

<div style="
font-size:13px;
letter-spacing:2px;
color:#718078;
">
BREATHE SMARTER. LIVE BETTER.
</div>

</div>
""", unsafe_allow_html=True)

# ==========================================
# 6. NAVIGATION
# ==========================================

nav1, nav2, nav3, nav4 = st.columns(4)

with nav1:
    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = "Home"
        st.rerun()

with nav2:
    if st.button("🗺️ Explore India", use_container_width=True):
        st.session_state.page = "Explore India"
        st.rerun()

with nav3:
    if st.button("🤖 AI Prediction", use_container_width=True):
        st.session_state.page = "AI Prediction"
        st.rerun()

with nav4:
    if st.button("ℹ️ About", use_container_width=True):
        st.session_state.page = "About"
        st.rerun()

st.divider()

# ==========================================
# 7. HOME PAGE
# ==========================================

if st.session_state.page == "Home":

    st.markdown("""
    <div style="
    background:linear-gradient(120deg,#123d32,#168568);
    padding:70px 55px;
    border-radius:25px;
    color:white;
    margin-top:15px;
    ">

    <p style="
    letter-spacing:3px;
    font-size:13px;
    color:#c9f5df;
    ">
    AI-POWERED AIR QUALITY INTELLIGENCE
    </p>

    <h1 style="
    color:white;
    font-size:58px;
    line-height:1.15;
    ">
    Every breath<br>tells a story.
    </h1>

    <p style="
    font-size:18px;
    color:#e0f4e9;
    max-width:650px;
    ">
    Discover India's air quality, understand pollution patterns
    and explore how air pollution can affect our health.
    </p>

    <p style="
    font-size:14px;
    color:#c9f5df;
    ">
    EXPLORE • ANALYSE • PREDICT • UNDERSTAND
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("🗺️ Explore Air Quality", type="primary"):
        st.session_state.page = "Explore India"
        st.rerun()

    st.write("")
    st.write("")

    st.markdown("## Air pollution is more than a number.")

    st.write("""
    Air pollution affects our environment, our daily lives
    and the air we breathe.

    AirAware transforms historical air-quality data into
    meaningful insights to help people better understand pollution.
    """)

    st.write("")

    st.markdown("## Discover what AirAware can do")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🗺️ Explore Cities")
        st.write(
            "Explore available Indian cities and their "
            "historical air-quality records."
        )

    with col2:
        st.markdown("### 🤖 AI Predictions")
        st.write(
            "Estimate AQI using pollutant readings "
            "and a trained machine-learning model."
        )

    with col3:
        st.markdown("### 💚 Health Awareness")
        st.write(
            "Understand AQI categories and general "
            "health precautions."
        )

    st.write("")
    st.markdown("## How AirAware works")

    steps = st.columns(4)

    step_data = [
        ("01", "Collect Data", "Use historical air-quality records."),
        ("02", "Analyse", "Study pollution and pollutant patterns."),
        ("03", "Predict", "Estimate AQI using machine learning."),
        ("04", "Understand", "Explore general health precautions.")
    ]

    for column, item in zip(steps, step_data):
        with column:
            st.markdown(f"### {item[0]}")
            st.markdown(f"**{item[1]}**")
            st.write(item[2])

    st.info(
        "AirAware uses historical air-quality data from 2015–2020. "
        "It does not currently provide live AQI readings."
    )

# ==========================================
# 8. EXPLORE INDIA PAGE
# ==========================================

elif st.session_state.page == "Explore India":

    st.title("🗺️ Explore India's Air Quality")

    st.write(
        "Discover historical pollution records for "
        "cities available in the AirAware dataset."
    )

    if df.empty:

        st.error(
            "Dataset could not be loaded. "
            "Please check your CSV file and data loader."
        )

    else:

        st.success("AirAware dataset connected successfully!")

        # DATASET OVERVIEW
        st.markdown("## Dataset Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Records", f"{len(df):,}")

        with col2:
            st.metric("Total Columns", len(df.columns))

        with col3:
            cities = get_available_cities(df)
            st.metric("Available Cities", len(cities))

        st.divider()

        # CITY SELECTION
        st.markdown("## Find Your City")

        if cities:

            selected_city = st.selectbox(
                "Select an Indian city",
                cities
            )

            city_data = df[
                df["City"].astype(str).str.strip()
                == selected_city
            ].copy()

            st.markdown(f"## 📍 {selected_city}")

            city_col1, city_col2 = st.columns(2)

            with city_col1:
                st.metric(
                    "Historical Records",
                    f"{len(city_data):,}"
                )

            with city_col2:
                st.metric(
                    "Available Data Columns",
                    len(city_data.columns)
                )

            st.divider()

            # AQI SUMMARY
            st.markdown("## Air Quality Summary")

            if "AQI" in city_data.columns:

                aqi = pd.to_numeric(
                    city_data["AQI"],
                    errors="coerce"
                ).dropna()

                if not aqi.empty:

                    a, b, c = st.columns(3)

                    with a:
                        st.metric(
                            "Average AQI",
                            f"{aqi.mean():.2f}"
                        )

                    with b:
                        st.metric(
                            "Minimum AQI",
                            f"{aqi.min():.2f}"
                        )

                    with c:
                        st.metric(
                            "Maximum AQI",
                            f"{aqi.max():.2f}"
                        )

                else:
                    st.warning("No valid AQI values found for this city.")

            else:
                st.warning(
                    "An AQI column was not found in the dataset."
                )

            # HISTORICAL DATA PREVIEW
            st.divider()

            st.markdown("## Historical Pollution Records")

            st.dataframe(
                city_data.head(50),
                use_container_width=True,
                hide_index=True
            )

            # DOWNLOAD CITY DATA
            csv_data = city_data.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇️ Download City Data",
                data=csv_data,
                file_name=f"{selected_city}_AirAware_Data.csv",
                mime="text/csv"
            )

        else:

            st.warning(
                "No city list found. Check whether your CSV "
                "contains a column named City."
            )

        # DATASET COLUMNS
        st.divider()

        st.markdown("## Dataset Information")

        st.write("Available columns:")

        st.write(list(df.columns))

        st.caption(
            "All displayed statistics are calculated from "
            "the selected city's actual historical records."
        )

# ==========================================
# 9. AI PREDICTION PAGE
# ==========================================

elif st.session_state.page == "AI Prediction":

    st.title("🤖 AirAware AI Prediction Lab")

    st.write("""
    Explore how pollutant readings can be used to estimate
    air quality using the trained machine-learning model.
    """)

    st.info(
        "The model connection and interactive pollutant "
        "simulator will be added in the next development stage."
    )

# ==========================================
# 10. ABOUT PAGE
# ==========================================

elif st.session_state.page == "About":

    st.title("🌿 About AirAware")

    st.write("""
    AirAware is an AI-powered air-quality and health-risk
    intelligence project.

    It combines data analysis, visualisation and machine learning
    to help people understand historical air pollution patterns.
    """)

    st.markdown("## Project Objectives")

    st.write("""
    - Explore historical air-quality data.
    - Understand pollution patterns across cities.
    - Estimate AQI using machine learning.
    - Provide general health-awareness information.
    """)

    st.markdown("## Technology Stack")

    st.write("""
    - Python
    - Pandas and NumPy
    - Plotly
    - Scikit-learn
    - Streamlit
    - GitHub
    """)

    st.markdown("## Dataset and Limitations")

    st.write("""
    AirAware uses historical air-quality data from 2015–2020.

    Its machine-learning model estimates AQI from pollutant
    readings. It does not forecast future AQI or replace
    official CPCB measurements.

    Health information is educational and is not medical advice.
    """)

# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="
text-align:center;
padding:25px;
color:#718078;
">

<div style="font-size:24px; font-weight:800; color:#123d32;">
🌿 AirAware
</div>

Understanding the air. Empowering better decisions.

<br>

<small>
AI-Powered Air Quality & Health Risk Intelligence System
</small>

</div>
""", unsafe_allow_html=True)
