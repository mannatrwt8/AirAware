
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "AirAware_Cleaned_Backup.csv"
IMAGE_DIR = ROOT / "assets" / "images"


@st.cache_data
def load_city_data():
    return pd.read_csv(DATA_PATH)


st.markdown("""
<div class="aa-section-label">AIR AWARE / EXPLORE INDIA</div>
<h1>Discover India's Air Quality</h1>
<p>Explore historical air pollution patterns across Indian cities.</p>
""", unsafe_allow_html=True)

try:
    df = load_city_data()
    df.columns = df.columns.astype(str).str.strip()
except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()

city_col = next(
    (c for c in df.columns if c.lower() == "city"), None
)
aqi_col = next(
    (c for c in df.columns if c.lower() in ["aqi", "air quality index"]),
    None
)

if city_col is None:
    st.error("City column was not found in your dataset.")
    st.stop()

cities = sorted(df[city_col].dropna().astype(str).unique())

if not cities:
    st.warning("No cities are available in the dataset.")
    st.stop()

st.markdown("### 🗺️ Explore Indian Cities")

selected_city = st.selectbox("Choose a city to explore", cities)

city_data = df[df[city_col].astype(str) == selected_city].copy()

if aqi_col:
    city_data[aqi_col] = pd.to_numeric(
        city_data[aqi_col], errors="coerce"
    )
    values = city_data[aqi_col].dropna()

    if not values.empty:
        c1, c2, c3 = st.columns(3)
        c1.metric("Average AQI", f"{values.mean():.1f}")
        c2.metric("Minimum AQI", f"{values.min():.1f}")
        c3.metric("Maximum AQI", f"{values.max():.1f}")

        st.markdown(f"### 📍 {selected_city}")
        st.write(f"Historical records available: **{len(city_data)}**")

coordinates = {
    "Delhi": (28.6139, 77.2090),
    "New Delhi": (28.6139, 77.2090),
    "Mumbai": (19.0760, 72.8777),
    "Ahmedabad": (23.0225, 72.5714),
    "Bengaluru": (12.9716, 77.5946),
    "Bangalore": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Kolkata": (22.5726, 88.3639),
    "Hyderabad": (17.3850, 78.4867),
    "Pune": (18.5204, 73.8567),
    "Jaipur": (26.9124, 75.7873),
    "Lucknow": (26.8467, 80.9462),
    "Patna": (25.5941, 85.1376),
    "Bhopal": (23.2599, 77.4127),
    "Chandigarh": (30.7333, 76.7794),
    "Visakhapatnam": (17.6868, 83.2185),
    "Amritsar": (31.6340, 74.8723),
    "Guwahati": (26.1445, 91.7362),
    "Kochi": (9.9312, 76.2673),
    "Thiruvananthapuram": (8.5241, 76.9366)
}

map_rows = []

for city in cities:
    if city in coordinates:
        lat, lon = coordinates[city]
        map_rows.append({
            "City": city,
            "Latitude": lat,
            "Longitude": lon
        })

st.markdown("### India's City Map")

if map_rows:
    map_df = pd.DataFrame(map_rows)

    fig_map = px.scatter_geo(
        map_df,
        lat="Latitude",
        lon="Longitude",
        hover_name="City",
        scope="asia",
        title="Explore available cities",
        projection="natural earth"
    )

    fig_map.update_geos(
        showcountries=True,
        countrycolor="#00c878",
        showland=True,
        landcolor="#123427",
        showocean=True,
        oceancolor="#061812",
        center={"lat": 22, "lon": 80},
        lataxis_range=[5, 38],
        lonaxis_range=[67, 98]
    )

    fig_map.update_traces(
        marker=dict(
            size=13,
            color="#00c878",
            line=dict(color="#a8f5cc", width=1)
        )
    )

    fig_map.update_layout(
        paper_bgcolor="#061812",
        plot_bgcolor="#061812",
        font_color="white",
        height=550
    )

    st.plotly_chart(fig_map, use_container_width=True)
else:
    st.info("No cities match the configured map locations.")

if aqi_col and not city_data[aqi_col].dropna().empty:
    st.markdown("### Historical AQI Distribution")

    fig = px.histogram(
        city_data,
        x=aqi_col,
        nbins=25,
        title=f"AQI Distribution — {selected_city}",
        color_discrete_sequence=["#00c878"]
    )

    fig.update_layout(
        paper_bgcolor="#061812",
        plot_bgcolor="#102b20",
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("### City Historical Records")
st.dataframe(
    city_data.head(100),
    use_container_width=True,
    hide_index=True
)

st.markdown("### Understanding Urban Air Pollution")

pollution_image = IMAGE_DIR / "polluted_city.jpg"

if pollution_image.exists():
    st.image(str(pollution_image), use_container_width=True)

st.caption(
    "AirAware uses historical dataset records. "
    "Map markers show city locations, not live AQI measurements."
)
