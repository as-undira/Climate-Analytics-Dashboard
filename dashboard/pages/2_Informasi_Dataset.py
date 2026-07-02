# =====================================================
# IMPORT
# =====================================================

import streamlit as st

from utils.loader import load_data

from utils.metrics import (

    get_dataset_overview,

    get_dataset_information,

    get_variable_information,

    get_descriptive_statistics

)

from utils.theme import load_theme

from utils.components import (

    section_header,

    overview_section,

    dataset_information,

    dataframe,

    download_button

)


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(

    page_title="Informasi Dataset",

    page_icon="📑",

    layout="wide"

)


# =====================================================
# LOAD THEME
# =====================================================

load_theme()


# =====================================================
# LOAD DATA
# =====================================================

df = load_data()

overview = get_dataset_overview(df)

info = get_dataset_information(df)

variables = get_variable_information(df)

statistics = get_descriptive_statistics(df)


# =====================================================
# HEADER
# =====================================================

st.title("📑 Informasi Dataset")

st.markdown(
"""
Halaman ini berisi informasi mengenai dataset yang digunakan
dalam analisis perubahan iklim Kota Denpasar.
"""
)

st.divider()


# =====================================================
# DATASET OVERVIEW
# =====================================================

section_header("Dataset Overview")

overview_section(overview)


# =====================================================
# INFORMASI DATASET
# =====================================================

section_header("Informasi Dataset")

dataset_information(info)


# =====================================================
# VARIABEL DATASET
# =====================================================

section_header("Variabel Dataset")

dataframe(variables)


# =====================================================
# STATISTIK DESKRIPTIF
# =====================================================

section_header("Statistik Deskriptif")

st.dataframe(

    statistics,

    use_container_width=True

)


# =====================================================
# PREVIEW DATASET
# =====================================================

section_header("Preview Dataset")

st.dataframe(

    df.head(20),

    use_container_width=True,

    hide_index=True

)


# =====================================================
# DOWNLOAD
# =====================================================

section_header("Download Dataset")

download_button(df)