import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="Analysis", page_icon="📊", layout="wide")

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("data/fact_weather.csv")

df["time_id"] = pd.to_numeric(df["time_id"], errors="coerce")
df = df.sort_values("time_id")

# =========================
# SIDEBAR FILTER
# =========================
st.sidebar.title("⚙️ Filters")

temp_min = float(df["temperature_2m"].min())
temp_max = float(df["temperature_2m"].max())

temp_range = st.sidebar.slider(
    "Temperature Range (°C)",
    temp_min,
    temp_max,
    (temp_min, temp_max)
)

df_filtered = df[
    (df["temperature_2m"] >= temp_range[0]) &
    (df["temperature_2m"] <= temp_range[1])
]

# =========================
# HEADER
# =========================
st.markdown("## 📊 Weather Analysis Dashboard")
st.markdown("Interactive KPI | Trend Analysis | Data Exploration")

st.markdown("---")

# =========================
# KPI METRICS
# =========================
col1, col2, col3, col4 = st.columns(4)

col1.metric("🌡️ Avg Temp", f"{df_filtered['temperature_2m'].mean():.2f} °C")
col2.metric("🔥 Max Temp", f"{df_filtered['temperature_2m'].max():.2f} °C")
col3.metric("💧 Humidity", f"{df_filtered['relative_humidity_2m'].mean():.2f} %")
col4.metric("🌬️ Wind", f"{df_filtered['wind_speed_10m'].mean():.2f} m/s")

st.markdown("---")

# =========================
# TEMPERATURE TREND
# =========================
st.subheader("🌡️ Temperature Trend")

fig1 = px.line(
    df_filtered,
    x="time_id",
    y="temperature_2m",
    markers=True,
    template="plotly_dark"
)

fig1.update_layout(
    paper_bgcolor="#0E1117",
    plot_bgcolor="#0E1117",
    font_color="#E8EAED"
)

st.plotly_chart(fig1, use_container_width=True)

# =========================
# HUMIDITY TREND
# =========================
st.subheader("💧 Humidity Trend")

fig2 = px.line(
    df_filtered,
    x="time_id",
    y="relative_humidity_2m",
    markers=True,
    template="plotly_dark"
)

fig2.update_layout(
    paper_bgcolor="#0E1117",
    plot_bgcolor="#0E1117",
    font_color="#E8EAED"
)

st.plotly_chart(fig2, use_container_width=True)

# =========================
# RAW DATA
# =========================
st.subheader("📁 Raw Data")
st.dataframe(df_filtered, use_container_width=True)