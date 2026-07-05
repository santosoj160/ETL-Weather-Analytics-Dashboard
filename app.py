# =========================
# 🌦️ WEATHER DASHBOARD - MAIN APP
# =========================

import streamlit as st

# =========================
# PAGE CONFIG (HARUS PALING ATAS)
# =========================
st.set_page_config(
    page_title="Weather Analytics Dashboard",
    page_icon="🌦️",
    layout="wide"
)

# =========================
# CUSTOM STYLE (PRO UI)
# =========================
st.markdown("""
<style>
.big-title {
    font-size: 42px;
    font-weight: 700;
    color: #4DA3FF;
    margin-bottom: 10px;
}

.subtitle {
    font-size: 18px;
    color: #AAB2C0;
    margin-bottom: 25px;
}

.card {
    background-color: #1A1D25;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #2A2F3A;
}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown('<div class="big-title">🌦️ Weather Analytics Dashboard</div>', unsafe_allow_html=True)

st.markdown('<div class="subtitle">End-to-End ETL • Data Analysis • Forecasting • Interactive BI Dashboard</div>', unsafe_allow_html=True)

st.markdown("---")

# =========================
# MAIN CONTENT
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📊 Analysis")
    st.markdown("Exploratory Data Analysis, KPI, and visualization.")

with col2:
    st.markdown("### 🏠 Home")
    st.markdown("Project overview and introduction.")

with col3:
    st.markdown("### 🤖 Forecast")
    st.markdown("Simple prediction using moving average model.")

st.markdown("---")

# =========================
# SIDEBAR
# =========================
st.sidebar.title("🧭 Navigation")
st.sidebar.success("Select a page above 👇")

st.sidebar.markdown("---")
st.sidebar.info(
    "💡 This dashboard is built using Streamlit + Pandas + Plotly"
)