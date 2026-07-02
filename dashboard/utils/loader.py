from pathlib import Path

import pandas as pd
import streamlit as st


## DATASET PATH

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "climate_denpasar_clean.csv"
)


# LOAD DATA
@st.cache_data(show_spinner=False)
def load_data():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan:\n{DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    # DATETIME
    df["dt_iso"] = pd.to_datetime(df["dt_iso"])

    df["tahun"] = df["dt_iso"].dt.year
    df["bulan"] = df["dt_iso"].dt.month
    df["hari"] = df["dt_iso"].dt.day

    # WEATHER
    if "weather_main" in df.columns:
        df["weather_main"] = (
            df["weather_main"]
            .fillna("Unknown")
            .astype(str)
        )

    if "weather_description" in df.columns:
        df["weather_description"] = (
            df["weather_description"]
            .fillna("-")
            .astype(str)
        )

    # RAIN
    rain_columns = [
        "rain_1h",
        "rain_3h",
        "rain_6h",
        "rain_12h",
        "rain_24h",
        "rain_today"
    ]

    for col in rain_columns:

        if col in df.columns:

            df[col] = (
                pd.to_numeric(
                    df[col],
                    errors="coerce"
                )
                .fillna(0)
            )

    available_rain = [
        c for c in rain_columns
        if c in df.columns
    ]

    if available_rain:

        df["total_hujan"] = (
            df[available_rain]
            .sum(axis=1)
        )

    else:

        df["total_hujan"] = 0

    # SORT
    df = (
        df
        .sort_values("dt_iso")
        .reset_index(drop=True)
    )

    return df