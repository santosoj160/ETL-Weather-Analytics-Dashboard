import streamlit as st
import pandas as pd

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="Forecast", page_icon="🤖", layout="wide")

# =========================
# TITLE
# =========================
st.markdown("## 🤖 Weather Forecast Dashboard")

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("data/fact_weather.csv")

df["time_id"] = pd.to_numeric(df["time_id"], errors="coerce")

# =========================
# SIMPLE FORECAST (MOVING AVERAGE)
# =========================
df["forecast_temp"] = df["temperature_2m"].rolling(window=5).mean()

# =========================
# PLOT
# =========================
st.line_chart(df[["temperature_2m", "forecast_temp"]])

st.info("📌 Forecast sederhana menggunakan Moving Average (baseline ML)")