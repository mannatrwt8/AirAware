
import streamlit as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGE_DIR = ROOT / "assets" / "images"

st.markdown("""
<div class="aa-hero">
    <div class="aa-eyebrow">AI-POWERED AIR QUALITY INTELLIGENCE</div>
    <h1>Every breath<br>tells a story.</h1>
    <p>
        Discover India's air quality. Explore pollution patterns,
        understand environmental changes and use artificial
        intelligence to interpret historical air-quality data.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
<div class="aa-section-label">WELCOME TO AIR AWARE</div>
<h2>Understand the air around you.</h2>
<p>
AirAware transforms historical air-quality records into
meaningful insights through data analytics, interactive
visualisations and machine learning.
</p>
""", unsafe_allow_html=True)

st.write("")

col1, col2 = st.columns([1.1, 1])

with col1:
    st.image(
        str(IMAGE_DIR / "clean_environment.jpg"),
        use_container_width=True
    )

with col2:
    st.markdown("### Why AirAware?")
    st.write("""
    Air pollution affects our environment and everyday life.
    Understanding pollution data helps us recognise patterns
    and become more aware of the air we breathe.
    """)
    st.markdown("""
    - Explore historical Indian city data.
    - Understand pollutant concentrations.
    - Analyse AQI trends.
    - Explore machine-learning estimates.
    """)

st.divider()

st.markdown("""
<div class="aa-section-label">DISCOVER THE PLATFORM</div>
<h2>Explore what AirAware offers</h2>
""", unsafe_allow_html=True)

features = [
    ("01", "Explore India", "Discover cities and their historical air-quality records."),
    ("02", "Air Quality Analysis", "Study AQI trends and pollutant concentrations."),
    ("03", "AI Prediction Lab", "Estimate AQI using the trained machine-learning model."),
    ("04", "Model Performance", "Understand model evaluation and prediction errors."),
    ("05", "Compare Cities", "Compare pollution patterns across Indian cities."),
    ("06", "Health Insights", "Learn about AQI categories and general precautions."),
    ("07", "Reports", "Explore and download historical city reports."),
    ("08", "About AirAware", "Understand the dataset, methodology and technology.")
]

columns = st.columns(4)

for i, (number, title, description) in enumerate(features):
    with columns[i % 4]:
        st.markdown(f"""
        <div class="aa-card">
            <div class="aa-number">{number}</div>
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

st.write("")
st.divider()

st.markdown("""
<div class="aa-section-label">OUR PURPOSE</div>
<h2>Turning environmental data into understanding.</h2>
<p>
AirAware brings historical data analysis, machine learning
and environmental awareness together in one platform.
</p>
""", unsafe_allow_html=True)

st.image(
    str(IMAGE_DIR / "polluted_city.jpg"),
    use_container_width=True
)

st.markdown("""
<div class="aa-footer">
    <div class="aa-logo">🌿 AirAware</div>
    <p>Every breath tells a story.</p>
    <p>Historical air-quality analysis | 2015–2020</p>
</div>
""", unsafe_allow_html=True)
