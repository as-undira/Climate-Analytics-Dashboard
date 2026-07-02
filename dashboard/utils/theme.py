import streamlit as st

def load_theme():

    st.markdown("""
<style>

/* GOOGLE FONT */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"]{
    font-family:'Inter',sans-serif;
}


/* BACKGROUND */
.stApp{
    background:#F8FAFC;
}

.block-container{
    max-width:1450px;
    padding-top:1.8rem;
    padding-bottom:2rem;
}

/* SIDEBAR */
section[data-testid="stSidebar"]{
    background:#FFFFFF;
    border-right:1px solid #E5E7EB;
}


/* HEADINGS */
h1{
    color:#0F172A;
    font-size:2.3rem;
    font-weight:800;
    margin-bottom:.2rem;
}

h2{
    color:#0F172A;
    font-weight:700;
}

h3{
    color:#0F172A;
    font-weight:700;
    margin-bottom:.5rem;
}

/* SECTION */
.section-card{
    background:#FFFFFF;
    border:1px solid #E5E7EB;
    border-radius:18px;
    padding:22px;
    margin-bottom:24px;
    box-shadow:0 4px 12px rgba(15,23,42,.05);
}

.section-title{
    font-size:22px;
    font-weight:700;
    color:#0F172A;
    padding-bottom:12px;
    margin-bottom:18px;
    border-bottom:1px solid #E2E8F0;
}


/* KPI CARD */
.kpi-card{
    background:#FFFFFF;
    border:1px solid #E5E7EB;
    border-radius:16px;
    padding:18px;
    min-height:110px;
    box-shadow:0 3px 10px rgba(15,23,42,.05);
    transition:.2s;
}

.kpi-card:hover{
    transform:translateY(-2px);
    border-color:#0F766E;
    box-shadow:0 8px 18px rgba(15,23,42,.08);
}

.kpi-title{
    color:#64748B;
    font-size:14px;
    margin-bottom:12px;
}

.kpi-value{
    color:#0F766E;
    font-size:30px;
    font-weight:700;
}


/* CHART */
div[data-testid="stPlotlyChart"]{
    background:#FFFFFF;
    border:1px solid #E5E7EB;
    border-radius:18px;
    padding:16px;
    box-shadow:0 4px 12px rgba(15,23,42,.05);
}


/* DATAFRAME */
div[data-testid="stDataFrame"]{
    border:1px solid #E5E7EB;
    border-radius:16px;
}


/* TABS */
button[data-baseweb="tab"]{
    background:#F1F5F9;
    border-radius:10px;
    padding:10px 18px;
    margin-right:8px;
    border:none;
    font-weight:600;
    transition:.2s;
}

button[data-baseweb="tab"]:hover{
    background:#E2E8F0;
}

button[data-baseweb="tab"][aria-selected="true"]{
    background:#0F766E;
    color:#FFFFFF;
}


/* BUTTON */
.stButton>button,
.stDownloadButton>button{
    width:100%;
    height:44px;
    border:none;
    border-radius:12px;
    background:#0F766E;
    color:#FFFFFF;
    font-weight:600;
}

.stButton>button:hover,
.stDownloadButton>button:hover{
    background:#14B8A6;
    color:#FFFFFF;
}


/* METRIC */
div[data-testid="metric-container"]{
    background:transparent;
    border:none;
    box-shadow:none;
    padding:0;
}


/* SCROLLBAR */
::-webkit-scrollbar{
    width:8px;
}

::-webkit-scrollbar-thumb{
    background:#CBD5E1;
    border-radius:20px;
}

</style>
""", unsafe_allow_html=True)