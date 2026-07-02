import streamlit as st


# SIDEBAR FILTER
def sidebar_filter(df):
    st.sidebar.title("🌍 Dashboard")
    st.sidebar.markdown(
        "### Analisis Tren Perubahan Iklim"
    )
    st.sidebar.divider()


    # FILTER TAHUN
    daftar_tahun = sorted(
        df["tahun"].unique()
    )

    tahun = st.sidebar.multiselect(
        "📅 Tahun",
        options=daftar_tahun,
        default=daftar_tahun
    )

    # ==================================================
    # FILTER BULAN
    # ==================================================

    daftar_bulan = sorted(
        df["bulan"].unique()
    )

    bulan = st.sidebar.multiselect(
        "🗓 Bulan",
        options=daftar_bulan,
        default=daftar_bulan,
        format_func=lambda x: {
            1: "Januari",
            2: "Februari",
            3: "Maret",
            4: "April",
            5: "Mei",
            6: "Juni",
            7: "Juli",
            8: "Agustus",
            9: "September",
            10: "Oktober",
            11: "November",
            12: "Desember"
        }.get(x, str(x))
    )

    # ==================================================
    # FILTER CUACA
    # ==================================================

    daftar_cuaca = sorted(
        df["weather_main"].unique()
    )

    cuaca = st.sidebar.multiselect(
        "🌦 Jenis Cuaca",
        options=daftar_cuaca,
        default=daftar_cuaca
    )

    # ==================================================
    # FILTER DATA
    # ==================================================

    df_filter = df[
        (df["tahun"].isin(tahun))
        &
        (df["bulan"].isin(bulan))
        &
        (df["weather_main"].isin(cuaca))
    ].copy()

    st.sidebar.divider()

    # ==================================================
    # INFORMASI
    # ==================================================

    st.sidebar.markdown("### 📊 Informasi")

    st.sidebar.metric(
        "Jumlah Data",
        f"{len(df_filter):,}"
    )

    if len(df_filter) > 0:

        periode = (
            f"{df_filter['tahun'].min()} - "
            f"{df_filter['tahun'].max()}"
        )

    else:

        periode = "-"

    st.sidebar.metric(
        "Periode",
        periode
    )

    st.sidebar.metric(
        "Rata-rata Suhu",
        f"{df_filter['temp'].mean():.2f} °C"
        if len(df_filter) > 0 else "-"
    )

    st.sidebar.metric(
        "Rata-rata Kelembapan",
        f"{df_filter['humidity'].mean():.2f} %"
        if len(df_filter) > 0 else "-"
    )

    st.sidebar.divider()

    # ==================================================
    # RESET
    # ==================================================

    if st.sidebar.button(
        "🔄 Reset Cache",
        use_container_width=True
    ):

        st.cache_data.clear()

        st.rerun()

    return df_filter