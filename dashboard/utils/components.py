import pandas as pd
import streamlit as st


# =====================================================
# PAGE HEADER
# =====================================================

def page_header():

    st.title("🌍 Climate Analytics Dashboard")

    st.markdown("""
Visualisasi Perubahan Iklim Kota Denpasar berdasarkan **Denpasar, Bali Historical Weather Data**.

Dashboard ini menyajikan visualisasi parameter iklim meliputi temperatur, kelembapan, tekanan udara,
kecepatan angin, curah hujan, tutupan awan, distribusi jenis cuaca, hubungan antarparameter,
serta analisis nilai ekstrem tahunan.
""")


# =====================================================
# SECTION HEADER
# =====================================================

def section_header(title, description=""):

    st.subheader(title)

    if description:
        st.caption(description)


# =====================================================
# KPI CARD
# =====================================================

def kpi_card(title, value, unit=""):

    st.markdown(
        f"""
<div class="kpi-card">

<div class="kpi-title">
{title}
</div>

<div class="kpi-value">
{value} {unit}
</div>

</div>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# KPI SECTION
# =====================================================

def kpi_section(metrics):

    row1 = st.columns(3)

    with row1[0]:
        kpi_card(
            "Rata-Rata Temperatur",
            metrics["temperature"],
            "°C"
        )

    with row1[1]:
        kpi_card(
            "Rata-Rata Kelembapan",
            metrics["humidity"],
            "%"
        )

    with row1[2]:
        kpi_card(
            "Rata-Rata Tekanan Udara",
            metrics["pressure"],
            "hPa"
        )

    row2 = st.columns(3)

    with row2[0]:
        kpi_card(
            "Rata-Rata Kecepatan Angin",
            metrics["wind_speed"],
            "m/s"
        )

    with row2[1]:
        kpi_card(
            "Rata-Rata Curah Hujan",
            metrics["rainfall"],
            "mm"
        )

    with row2[2]:
        kpi_card(
            "Rata-Rata Tutupan Awan",
            metrics["cloud_cover"],
            "%"
        )


# =====================================================
# OVERVIEW SECTION
# =====================================================

def overview_section(overview):

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        kpi_card(
            "Jumlah Data",
            f"{overview['rows']:,}"
        )

    with col2:
        kpi_card(
            "Jumlah Variabel",
            overview["columns"]
        )

    with col3:
        kpi_card(
            "Rentang Tahun",
            f"{overview['start_year']} - {overview['end_year']}"
        )

    with col4:
        kpi_card(
            "Missing Value",
            overview["missing"]
        )

# =====================================================
# DATASET INFORMATION
# =====================================================

def dataset_information(info):

    df = pd.DataFrame({

        "Informasi": info.keys(),
        "Keterangan": info.values()

    })

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# DATAFRAME
# =====================================================

def dataframe(df):

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        height=420
    )


# =====================================================
# DOWNLOAD BUTTON
# =====================================================

def download_button(df):

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Dataset",
        csv,
        file_name="climate_denpasar_clean.csv",
        mime="text/csv",
        use_container_width=True
    )


# =====================================================
# FOOTER
# =====================================================

def footer():

    st.divider()

    st.caption("""
Climate Analytics Dashboard

Analitik dan Visualisasi Data

Dataset:
Denpasar, Bali Historical Weather Data

Source:
Kaggle (cornflake15)
""")