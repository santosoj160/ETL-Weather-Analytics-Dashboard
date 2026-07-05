import streamlit as st

st.set_page_config(page_title="Home", page_icon="🏠", layout="wide")

# =========================
# STYLE
# =========================
st.markdown("""
<style>
.main {background-color:#0E1117;}
h1,h2,h3 {color:#4DA3FF;}
p {color:#E8EAED;}
</style>
""", unsafe_allow_html=True)

# =========================
# HOME CONTENT
# =========================
st.markdown("## 🏠 Home Dashboard")

st.markdown("""
### 👋 Welcome

Project ini mencakup:
- ETL Pipeline (Data Processing)
- Exploratory Data Analysis
- Interactive Dashboard
- Forecasting (Basic ML)

""")

st.info("👉 Masuk ke menu Analysis untuk melihat grafik & KPI")