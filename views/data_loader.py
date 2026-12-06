
import pandas as pd
import streamlit as st
from pathlib import Path

# Dataset location
DATA_PATH = Path("AirAware_Cleaned_Backup.csv")


@st.cache_data
def load_air_quality_data():

    if not DATA_PATH.exists():
        st.error("AirAware dataset not found!")
        return pd.DataFrame()

    try:
        df = pd.read_csv(DATA_PATH)

        # Clean column names
        df.columns = (
            df.columns.astype(str)
            .str.strip()
        )

        # Remove extra spaces from text columns
        for column in df.select_dtypes(include="object").columns:
            df[column] = df[column].str.strip()

        return df

    except Exception as error:
        st.error(f"Error loading dataset: {error}")
        return pd.DataFrame()


def get_available_cities(df):

    if df.empty or "City" not in df.columns:
        return []

    return sorted(df["City"].dropna().unique().tolist())
