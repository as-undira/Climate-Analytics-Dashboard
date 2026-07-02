import streamlit as st

from utils.loader import load_data
from utils.metrics import get_metrics
from utils.theme import load_theme
from utils.components import (
    page_header,
    section_header,
    kpi_section,
    footer
)
from utils.charts import (
    PLOT_CONFIG,
    temperature_chart,
    humidity_chart,
    pressure_chart,
    wind_chart,
    rain_chart,
    cloud_chart,
    weather_distribution_chart,
    correlation_heatmap,
    top_temperature_chart,
    top_rainfall_chart
)

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Climate Analytics Dashboard",
    page_icon="🌍",
    layout="wide"
)

# =====================================================
# LOAD
# =====================================================

load_theme()

df = load_data()
metrics = get_metrics(df)

# =====================================================
# HEADER
# =====================================================

page_header()

st.markdown("<br>", unsafe_allow_html=True)

# =====================================================
# KPI
# =====================================================

with st.container():

    section_header(
        "Ringkasan Parameter Iklim",
        "Ringkasan nilai rata-rata seluruh parameter iklim berdasarkan dataset."
    )

    kpi_section(metrics)

st.divider()

# =====================================================
# ANALISIS TREN
# =====================================================

with st.container():

    section_header(
        "Analisis Tren Parameter Iklim",
        "Pilih parameter untuk melihat perubahan rata-rata berdasarkan tahun."
    )

    tab_temp, tab_hum, tab_press, tab_wind, tab_rain, tab_cloud = st.tabs([
        "🌡 Temperatur",
        "💧 Kelembapan",
        "🧭 Tekanan Udara",
        "🌬 Kecepatan Angin",
        "🌧 Curah Hujan",
        "☁ Tutupan Awan"
    ])

    with tab_temp:

        st.plotly_chart(
            temperature_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

    with tab_hum:

        st.plotly_chart(
            humidity_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

    with tab_press:

        st.plotly_chart(
            pressure_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

    with tab_wind:

        st.plotly_chart(
            wind_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

    with tab_rain:

        st.plotly_chart(
            rain_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

    with tab_cloud:

        st.plotly_chart(
            cloud_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

st.divider()

# =====================================================
# DISTRIBUSI JENIS CUACA
# =====================================================

with st.container():

    section_header(
        "Distribusi Jenis Cuaca dan Korelasi Antarparameter",
        "Distribusi kategori cuaca serta hubungan antarparameter iklim."
    )

    col1, col2 = st.columns([1, 1.35], gap="large")

    with col1:

        st.plotly_chart(
            weather_distribution_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

    with col2:

        st.plotly_chart(
            correlation_heatmap(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

st.divider()

# =====================================================
# ANALISIS NILAI EKSTREM
# =====================================================

with st.container():

    section_header(
        "Analisis Nilai Ekstrem Tahunan",
        "Sepuluh tahun dengan rata-rata temperatur dan curah hujan tertinggi."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        st.plotly_chart(
            top_temperature_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

    with col2:

        st.plotly_chart(
            top_rainfall_chart(df),
            use_container_width=True,
            config=PLOT_CONFIG
        )

# =====================================================
# FOOTER
# =====================================================

footer()