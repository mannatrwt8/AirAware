

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -----------------------------------
# 1. FILE PATHS
# -----------------------------------

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "AirAware_Cleaned_Backup.csv"


# -----------------------------------
# 2. LOAD DATASET
# -----------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.astype(str).str.strip()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    return df


try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset loading failed: {e}")
    st.stop()


# -----------------------------------
# 3. PAGE HEADING
# -----------------------------------

st.markdown("""
<div class="aa-section-label">AIR AWARE / AIR QUALITY ANALYSIS</div>
<h1>Understand the Air We Breathe</h1>
<p>
Explore AQI levels, major air pollutants and historical
pollution patterns across Indian cities.
</p>
""", unsafe_allow_html=True)


# -----------------------------------
# 4. FILTERS
# -----------------------------------

st.markdown("## Select Your Analysis")

cities = sorted(df["City"].dropna().unique())

selected_city = st.selectbox(
    "Select City",
    ["All India"] + cities
)

years = sorted(df["Year"].dropna().unique())

selected_year = st.selectbox(
    "Select Year",
    ["All Years"] + [int(y) for y in years]
)

filtered_df = df.copy()

if selected_city != "All India":
    filtered_df = filtered_df[
        filtered_df["City"] == selected_city
    ]

if selected_year != "All Years":
    filtered_df = filtered_df[
        filtered_df["Year"] == selected_year
    ]

if filtered_df.empty:
    st.warning("No records available for these filters.")
    st.stop()


# -----------------------------------
# 5. AQI OVERVIEW
# -----------------------------------

st.markdown("## Air Quality Overview")

filtered_df["AQI"] = pd.to_numeric(
    filtered_df["AQI"], errors="coerce"
)

aqi_values = filtered_df["AQI"].dropna()

if not aqi_values.empty:

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Average AQI",
        f"{aqi_values.mean():.1f}"
    )

    col2.metric(
        "Highest AQI",
        f"{aqi_values.max():.1f}"
    )

    col3.metric(
        "Lowest AQI",
        f"{aqi_values.min():.1f}"
    )

    col4.metric(
        "Total Records",
        f"{len(filtered_df):,}"
    )


# -----------------------------------
# 6. AQI CATEGORY DISTRIBUTION
# -----------------------------------

st.markdown("## AQI Category Distribution")

if "AQI_Bucket" in filtered_df.columns:

    category_data = (
        filtered_df["AQI_Bucket"]
        .dropna()
        .value_counts()
        .reset_index()
    )

    category_data.columns = ["Category", "Records"]

    if not category_data.empty:

        fig_category = px.pie(
            category_data,
            names="Category",
            values="Records",
            hole=0.45,
            title="Distribution of AQI Categories"
        )

        fig_category.update_layout(
            paper_bgcolor="#061812",
            font_color="white"
        )

        st.plotly_chart(
            fig_category,
            use_container_width=True
        )


# -----------------------------------
# 7. POLLUTANT ANALYSIS
# -----------------------------------

st.markdown("## Major Air Pollutants")

pollutants = [
    "PM2.5",
    "PM10",
    "NO",
    "NO2",
    "NOx",
    "NH3",
    "CO",
    "SO2",
    "O3"
]

available_pollutants = [
    col for col in pollutants
    if col in filtered_df.columns
]

for col in available_pollutants:
    filtered_df[col] = pd.to_numeric(
        filtered_df[col], errors="coerce"
    )

pollutant_means = (
    filtered_df[available_pollutants]
    .mean()
    .dropna()
    .reset_index()
)

pollutant_means.columns = [
    "Pollutant",
    "Average Concentration"
]

if not pollutant_means.empty:

    fig_pollutants = px.bar(
        pollutant_means,
        x="Pollutant",
        y="Average Concentration",
        title="Average Pollutant Values",
        color="Average Concentration",
        color_continuous_scale="Greens"
    )

    fig_pollutants.update_layout(
        paper_bgcolor="#061812",
        plot_bgcolor="#102b20",
        font_color="white"
    )

    st.plotly_chart(
        fig_pollutants,
        use_container_width=True
    )


# -----------------------------------
# 8. HISTORICAL AQI TREND
# -----------------------------------

st.markdown("## Historical AQI Trend")

trend_data = filtered_df.dropna(
    subset=["Date", "AQI"]
).copy()

if not trend_data.empty:

    trend_data["Month"] = (
        trend_data["Date"].dt.to_period("M").astype(str)
    )

    monthly_data = (
        trend_data.groupby("Month")["AQI"]
        .mean()
        .reset_index()
    )

    fig_trend = px.line(
        monthly_data,
        x="Month",
        y="AQI",
        markers=True,
        title="Monthly Average AQI Trend"
    )

    fig_trend.update_traces(
        line=dict(color="#00c878", width=3)
    )

    fig_trend.update_layout(
        paper_bgcolor="#061812",
        plot_bgcolor="#102b20",
        font_color="white",
        xaxis_title="Month",
        yaxis_title="Average AQI"
    )

    st.plotly_chart(
        fig_trend,
        use_container_width=True
    )


# -----------------------------------
# 9. POLLUTION DATA TABLE
# -----------------------------------

st.markdown("## Detailed Air Quality Records")

display_columns = [
    col for col in [
        "City", "Date", "PM2.5", "PM10",
        "NO2", "CO", "SO2", "O3",
        "AQI", "AQI_Bucket"
    ]
    if col in filtered_df.columns
]

st.dataframe(
    filtered_df[display_columns].head(200),
    use_container_width=True,
    hide_index=True
)


# -----------------------------------
# 10. INFORMATION
# -----------------------------------

st.markdown("""
## Why Air Quality Analysis Matters?

Air quality analysis helps us understand:

- How pollution levels change over time.
- Which pollutants are present in the air.
- How AQI categories are distributed.
- Differences in pollution patterns across cities.

AirAware uses historical dataset records for this analysis.
These values are not live monitoring measurements.
""")

st.caption(
    "Data source: AirAware cleaned historical dataset."
)
