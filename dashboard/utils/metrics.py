import pandas as pd

# KPI METRICS
def get_metrics(df: pd.DataFrame) -> dict:
    """
    Menghasilkan ringkasan parameter iklim
    untuk ditampilkan pada KPI Dashboard.
    """

    metrics = {
        "temperature": round(df["temp"].mean(), 2),
        "humidity": round(df["humidity"].mean(), 2),
        "pressure": round(df["pressure"].mean(), 2),
        "wind_speed": round(df["wind_speed"].mean(), 2),
        "rainfall": round(df["total_hujan"].mean(), 2),
        "cloud_cover": round(df["clouds_all"].mean(), 2),
    }
    return metrics

# DATASET OVERVIEW
def get_dataset_overview(df: pd.DataFrame) -> dict:
    """
    Informasi singkat dataset
    untuk halaman Informasi Dataset.
    """

    overview = {
        "rows": len(df),
        "columns": len(df.columns),
        "missing": int(df.isna().sum().sum()),
        "start_year": int(df["tahun"].min()),
        "end_year": int(df["tahun"].max()),
    }
    return overview

# DESCRIPTIVE STATISTICS
def get_descriptive_statistics(df: pd.DataFrame):

    numeric_columns = [
        "temp",
        "temp_min",
        "temp_max",
        "pressure",
        "humidity",
        "wind_speed",
        "clouds_all",
        "total_hujan"
    ]

    available_columns = [
        col
        for col in numeric_columns
        if col in df.columns
    ]

    return (
        df[available_columns]
        .describe()
        .T
        .round(2)
    )

# DATASET INFORMATION
def get_dataset_information(df: pd.DataFrame):

    information = {
        "Nama Dataset":"Denpasar, Bali Historical Weather Data",
        "Lokasi":"Denpasar, Bali, Indonesia",
        "Sumber":"Kaggle",
        "Penyedia":"cornflake15",
        "Periode":f"{df['tahun'].min()} - {df['tahun'].max()}",
        "Jumlah Data":f"{len(df):,}",
        "Jumlah Variabel":f"{len(df.columns):,}",
        "Format":"CSV"
    }

    return information

# VARIABLES
def get_variable_information(df: pd.DataFrame):

    description = {
        "dt_iso":"Tanggal dan waktu pengamatan",
        "temp":"Temperatur",
        "temp_min":"Temperatur minimum",
        "temp_max":"Temperatur maksimum",
        "pressure":"Tekanan udara",
        "humidity":"Kelembapan",
        "wind_speed":"Kecepatan angin",
        "clouds_all":"Tutupan awan",
        "weather_main":"Kategori cuaca",
        "weather_description":"Deskripsi cuaca",
        "total_hujan":"Total curah hujan"
    }

    variable_df = pd.DataFrame({

        "Variabel": df.columns,

        "Tipe Data": [

            str(dtype)

            for dtype in df.dtypes

        ],

        "Deskripsi": [

            description.get(col, "-")

            for col in df.columns

        ]

    })

    return variable_df


# =====================================================
# TOP TEMPERATURE YEARS
# =====================================================

def get_top_temperature(df: pd.DataFrame):

    top = (

        df.groupby("tahun")["temp"]

        .mean()

        .reset_index()

        .sort_values(

            by="temp",

            ascending=False

        )

        .head(10)

    )

    top.columns = [

        "Tahun",

        "Rata-Rata Temperatur"

    ]

    return top


# =====================================================
# TOP RAINFALL YEARS
# =====================================================

def get_top_rainfall(df: pd.DataFrame):

    top = (

        df.groupby("tahun")["total_hujan"]

        .mean()

        .reset_index()

        .sort_values(

            by="total_hujan",

            ascending=False

        )

        .head(10)

    )

    top.columns = [

        "Tahun",

        "Rata-Rata Curah Hujan"

    ]

    return top