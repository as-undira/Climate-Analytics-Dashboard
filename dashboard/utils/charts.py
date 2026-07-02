import plotly.express as px
import plotly.graph_objects as go


# =====================================================
# COLOR PALETTE
# =====================================================

PRIMARY = "#0F766E"

TEMP = "#EF4444"

HUMIDITY = "#3B82F6"

PRESSURE = "#8B5CF6"

WIND = "#10B981"

RAIN = "#2563EB"

CLOUD = "#64748B"


# =====================================================
# PLOTLY CONFIG
# =====================================================

PLOT_CONFIG = {

    "displaylogo": False,

    "displayModeBar": False,

    "responsive": True,

    "scrollZoom": False

}


# =====================================================
# GLOBAL LAYOUT
# =====================================================

def apply_layout(

    fig,

    title,

    x_title="",

    y_title=""

):

    fig.update_layout(

        title=dict(

            text=title,

            x=0,

            xanchor="left",

            font=dict(

                size=20,

                color="#0F172A"

            )

        ),

        template="plotly_white",

        height=500,

        margin=dict(

            l=30,

            r=30,

            t=70,

            b=30

        ),

        paper_bgcolor="white",

        plot_bgcolor="white",

        hovermode="x unified",

        font=dict(

            family="Inter",

            size=14

        ),

        legend=dict(

            orientation="h",

            y=1.05,

            x=1,

            xanchor="right"

        )

    )

    fig.update_xaxes(

        title=x_title,

        showgrid=True,

        gridcolor="#E5E7EB",

        zeroline=False

    )

    fig.update_yaxes(

        title=y_title,

        showgrid=True,

        gridcolor="#E5E7EB",

        zeroline=False

    )

    return fig


# =====================================================
# TEMPERATURE
# =====================================================

def temperature_chart(df):

    data = (

        df.groupby("tahun")["temp"]

        .mean()

        .reset_index()

    )

    fig = px.line(

        data,

        x="tahun",

        y="temp",

        markers=True

    )

    fig.update_traces(

        line_color=TEMP,

        line_width=3,

        marker_size=8

    )

    return apply_layout(

        fig,

        "Tren Rata-Rata Temperatur",

        "Tahun",

        "Temperatur (°C)"

    )


# =====================================================
# HUMIDITY
# =====================================================

def humidity_chart(df):

    data = (

        df.groupby("tahun")["humidity"]

        .mean()

        .reset_index()

    )

    fig = px.line(

        data,

        x="tahun",

        y="humidity",

        markers=True

    )

    fig.update_traces(

        line_color=HUMIDITY,

        line_width=3,

        marker_size=8

    )

    return apply_layout(

        fig,

        "Tren Rata-Rata Kelembapan",

        "Tahun",

        "Kelembapan (%)"

    )


# =====================================================
# PRESSURE
# =====================================================

def pressure_chart(df):

    data = (

        df.groupby("tahun")["pressure"]

        .mean()

        .reset_index()

    )

    fig = px.line(

        data,

        x="tahun",

        y="pressure",

        markers=True

    )

    fig.update_traces(

        line_color=PRESSURE,

        line_width=3,

        marker_size=8

    )

    return apply_layout(

        fig,

        "Tren Rata-Rata Tekanan Udara",

        "Tahun",

        "Tekanan (hPa)"

    )


# =====================================================
# WIND SPEED
# =====================================================

def wind_chart(df):

    data = (

        df.groupby("tahun")["wind_speed"]

        .mean()

        .reset_index()

    )

    fig = px.line(

        data,

        x="tahun",

        y="wind_speed",

        markers=True

    )

    fig.update_traces(

        line_color=WIND,

        line_width=3,

        marker_size=8

    )

    return apply_layout(

        fig,

        "Tren Rata-Rata Kecepatan Angin",

        "Tahun",

        "Kecepatan Angin (m/s)"

    )
    
# =====================================================
# RAINFALL
# =====================================================

def rain_chart(df):

    data = (

        df.groupby("tahun")["total_hujan"]

        .mean()

        .reset_index()

    )

    fig = px.line(

        data,

        x="tahun",

        y="total_hujan",

        markers=True

    )

    fig.update_traces(

        line_color=RAIN,

        line_width=3,

        marker_size=8

    )

    return apply_layout(

        fig,

        "Tren Rata-Rata Curah Hujan",

        "Tahun",

        "Curah Hujan (mm)"

    )


# =====================================================
# CLOUD COVER
# =====================================================

def cloud_chart(df):

    data = (

        df.groupby("tahun")["clouds_all"]

        .mean()

        .reset_index()

    )

    fig = px.line(

        data,

        x="tahun",

        y="clouds_all",

        markers=True

    )

    fig.update_traces(

        line_color=CLOUD,

        line_width=3,

        marker_size=8

    )

    return apply_layout(

        fig,

        "Tren Rata-Rata Tutupan Awan",

        "Tahun",

        "Tutupan Awan (%)"

    )


# =====================================================
# WEATHER DISTRIBUTION
# =====================================================

def weather_distribution_chart(df):

    data = (

        df["weather_main"]

        .value_counts()

        .reset_index()

    )

    data.columns = [

        "Jenis Cuaca",

        "Jumlah"

    ]

    fig = px.bar(

        data,

        x="Jumlah",

        y="Jenis Cuaca",

        orientation="h",

        text="Jumlah",

        color="Jumlah",

        color_continuous_scale="Teal"

    )

    fig.update_traces(

        textposition="outside"

    )

    fig.update_layout(

        coloraxis_showscale=False

    )

    return apply_layout(

        fig,

        "Distribusi Jenis Cuaca",

        "Jumlah Data",

        ""

    )


# =====================================================
# CORRELATION HEATMAP
# =====================================================

def correlation_heatmap(df):

    columns = [

        "temp",

        "temp_min",

        "temp_max",

        "pressure",

        "humidity",

        "wind_speed",

        "clouds_all",

        "total_hujan"

    ]

    available = [

        col

        for col in columns

        if col in df.columns

    ]

    corr = (

        df[available]

        .corr(

            numeric_only=True

        )

    )

    fig = go.Figure(

        data=go.Heatmap(

            z=corr.values,

            x=corr.columns,

            y=corr.columns,

            colorscale="RdBu_r",

            zmin=-1,

            zmax=1,

            text=corr.round(2),

            texttemplate="%{text}",

            hovertemplate=(

                "<b>%{x}</b><br>"

                "<b>%{y}</b><br>"

                "Korelasi = %{z:.2f}"

                "<extra></extra>"

            )

        )

    )

    return apply_layout(

        fig,

        "Korelasi Antarparameter"

    )
    
# =====================================================
# TOP 10 TEMPERATURE YEARS
# =====================================================

def top_temperature_chart(df):

    data = (

        df.groupby("tahun")["temp"]

        .mean()

        .reset_index()

        .sort_values(

            by="temp",

            ascending=False

        )

        .head(10)

        .sort_values(

            by="temp",

            ascending=True

        )

    )

    fig = px.bar(

        data,

        x="temp",

        y="tahun",

        orientation="h",

        text="temp",

        color="temp",

        color_continuous_scale="Reds"

    )

    fig.update_traces(

        texttemplate="%{text:.2f}",

        textposition="outside"

    )

    fig.update_layout(

        coloraxis_showscale=False

    )

    return apply_layout(

        fig,

        "10 Tahun dengan Temperatur Tertinggi",

        "Temperatur (°C)",

        ""

    )


# =====================================================
# TOP 10 RAINFALL YEARS
# =====================================================

def top_rainfall_chart(df):

    data = (

        df.groupby("tahun")["total_hujan"]

        .mean()

        .reset_index()

        .sort_values(

            by="total_hujan",

            ascending=False

        )

        .head(10)

        .sort_values(

            by="total_hujan",

            ascending=True

        )

    )

    fig = px.bar(

        data,

        x="total_hujan",

        y="tahun",

        orientation="h",

        text="total_hujan",

        color="total_hujan",

        color_continuous_scale="Blues"

    )

    fig.update_traces(

        texttemplate="%{text:.2f}",

        textposition="outside"

    )

    fig.update_layout(

        coloraxis_showscale=False

    )

    return apply_layout(

        fig,

        "10 Tahun dengan Curah Hujan Tertinggi",

        "Curah Hujan (mm)",

        ""

    )


# =====================================================
# PREVIEW TABLE
# =====================================================

def preview_table(df, rows=20):

    return df.head(rows)


# =====================================================
# DESCRIPTIVE STATISTICS
# =====================================================

def descriptive_statistics(df):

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

    available = [

        col

        for col in numeric_columns

        if col in df.columns

    ]

    return (

        df[available]

        .describe()

        .round(2)

    )


# =====================================================
# DATASET INFORMATION
# =====================================================

def dataset_information():

    return {

        "Nama Dataset":
            "Denpasar, Bali Historical Weather Data",

        "Lokasi":
            "Denpasar, Bali, Indonesia",

        "Sumber":
            "Kaggle",

        "Penyedia":
            "cornflake15",

        "Format":
            "CSV"

    }