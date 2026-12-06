
import streamlit as st
from pathlib import Path

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------
st.set_page_config(
    page_title="AirAware | Understand Your Air",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ----------------------------------
# LOAD CUSTOM CSS
# ----------------------------------
css_path = Path("assets/style.css")

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

# ----------------------------------
# SESSION STATE
# ----------------------------------
if "page" not in st.session_state:
    st.session_state.page = "Home"

# ----------------------------------
# NAVIGATION
# ----------------------------------
st.markdown("""
<div style="display:flex; justify-content:space-between;
align-items:center; padding:10px 0 25px 0;">

<div style="font-size:27px; font-weight:800; color:#123d32;">
🌿 AirAware
</div>

<div style="font-size:14px; color:#718078;">
BREATHE SMARTER. LIVE BETTER.
</div>

</div>
""", unsafe_allow_html=True)

nav1, nav2, nav3, nav4 = st.columns(4)

with nav1:
    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = "Home"

with nav2:
    if st.button("🗺️ Explore India", use_container_width=True):
        st.session_state.page = "Explore India"

with nav3:
    if st.button("🤖 AI Prediction", use_container_width=True):
        st.session_state.page = "AI Prediction"

with nav4:
    if st.button("ℹ️ About", use_container_width=True):
        st.session_state.page = "About"

st.divider()

# ----------------------------------
# HOME PAGE
# ----------------------------------
if st.session_state.page == "Home":

    st.markdown("""
    <div style="
        background:linear-gradient(120deg,#123d32,#168568);
        padding:65px 55px;
        border-radius:25px;
        color:white;
        margin-top:15px;
    ">

    <p style="letter-spacing:3px; font-size:13px; color:#c9f5df;">
    AI-POWERED AIR QUALITY INTELLIGENCE
    </p>

    <h1 style="color:white; font-size:55px; line-height:1.15;">
    Every breath<br>tells a story.
    </h1>

    <p style="font-size:18px; color:#e0f4e9; max-width:650px;">
    Discover India's air quality, understand pollution patterns
    and explore how air pollution can affect our health.
    </p>

    <p style="font-size:14px; color:#c9f5df;">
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

    st.markdown("""
    Air pollution affects the environment, our daily lives and
    the air we breathe.

    AirAware transforms historical air-quality data into meaningful
    insights so that people can better understand pollution.
    """)

    st.write("")

    st.markdown("## Discover what AirAware can do")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### 🗺️")
        st.markdown("**Explore Cities**")
        st.write("Explore available Indian cities and their historical air-quality records.")

    with c2:
        st.markdown("### 🤖")
        st.markdown("**AI Predictions**")
        st.write("Estimate AQI using pollutant readings and a trained machine-learning model.")

    with c3:
        st.markdown("### 💚")
        st.markdown("**Health Awareness**")
        st.write("Understand AQI categories and general precautions.")

    st.write("")
    st.write("")

    st.markdown("## How AirAware works")

    st.markdown("""
    **01 — Collect Data**

    Historical air-quality records provide the foundation.

    **02 — Analyse Pollution**

    Explore pollutants, patterns and differences between cities.

    **03 — Estimate AQI**

    A machine-learning model estimates AQI from pollutant inputs.

    **04 — Understand the Impact**

    Learn about general health precautions associated with air quality.
    """)

    st.write("")
    st.info(
        "AirAware uses historical data from 2015–2020. "
        "It does not currently provide live AQI readings."
    )

# ----------------------------------
# EXPLORE INDIA PAGE
# ----------------------------------
elif st.session_state.page == "Explore India":

    st.title("🗺️ Explore India's Air Quality")

    st.write(
        "Discover historical pollution records for cities "
        "available in the AirAware dataset."
    )

    st.info(
        "Our next development step will connect this page "
        "to your actual dataset and interactive India map."
    )

# ----------------------------------
# AI PREDICTION PAGE
# ----------------------------------
elif st.session_state.page == "AI Prediction":

    st.title("🤖 AirAware AI Prediction Lab")

    st.write(
        "Explore how pollutant readings can be used "
        "to estimate air quality."
    )

    st.info(
        "We'll connect your trained machine-learning model "
        "to this page in a later step."
    )

# ----------------------------------
# ABOUT PAGE
# ----------------------------------
elif st.session_state.page == "About":

    st.title("🌿 About AirAware")

    st.write("""
    AirAware is an AI-powered air-quality and health-risk
    intelligence project.

    It combines data analysis, visualisation and machine learning
    to help people understand historical air pollution patterns.
    """)

    st.markdown("### Technology used")

    st.write("""
    - Python
    - Pandas and NumPy
    - Plotly
    - Scikit-learn
    - Streamlit
    """)

    st.markdown("### Project scope")

    st.write("""
    AirAware analyses historical air-quality data from 2015–2020.
    Its machine-learning model estimates AQI; it does not forecast
    future pollution or provide medical diagnoses.
    """)

# ----------------------------------
# FOOTER
# ----------------------------------
st.divider()

st.markdown("""
<div style="text-align:center; padding:20px; color:#718078;">
🌿 <b>AirAware</b><br>
Understanding the air. Empowering better decisions.<br>
<small>AI-Powered Air Quality & Health Risk Intelligence System</small>
</div>
""", unsafe_allow_html=True)
