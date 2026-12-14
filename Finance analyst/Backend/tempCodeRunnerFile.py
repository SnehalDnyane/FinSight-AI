import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# ── PAGE CONFIG ─────────────────────────────
st.set_page_config(
    page_title="Retail Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

# ── DARK UI ────────────────────────────────
st.markdown("""
<style>
body {background-color: #0f1117;}
.metric-box {
    background-color: #1a1d27;
    padding: 15px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ── LOAD DATA ──────────────────────────────
@st.cache_data
def load_data():
    base = r"D:/Finance analyst/Dataset"

    monthly  = pd.read_csv(base + "monthly_data.csv", parse_dates=['Month'])
    cleaned  = pd.read_csv(base + "retail_cleaned.csv", parse_dates=['Date'])
    daily    = pd.read_csv(base + "daily_data.csv", parse_dates=['Date'])
    lstm_fc  = pd.read_csv(base + "lstm_future_forecast.csv", parse_dates=['Date'])
    arima_fc = pd.read_csv(base + "arima_future_forecast.csv", parse_dates=['Date'])
    comp     = pd.read_csv(base + "model_comparison.csv")

    return monthly, cleaned, daily, lstm_fc, arima_fc, comp

monthly, cleaned, daily, lstm_fc, arima_fc, comp = load_data()

# ── SIDEBAR ────────────────────────────────
st.sidebar.title("🔍 Filters")

category = st.sidebar.multiselect(
    "Category",
    cleaned['Product Category'].unique(),
    default=cleaned['Product Category'].unique()
)

date_range = st.sidebar.date_input(
    "Date Range",
    [cleaned['Date'].min(), cleaned['Date'].max()]
)

filtered = cleaned[
    (cleaned['Product Category'].isin(category)) &
    (cleaned['Date'] >= pd.to_datetime(date_range[0])) &
    (cleaned['Date'] <= pd.to_datetime(date_range[1]))
]

# ── TITLE ──────────────────────────────────
st.title("📊 Retail Sales Intelligence Dashboard")
st.markdown("### Forecasting • Insights • Decision Making")

# ── KPI ────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

c1.metric("Revenue", f"₹{filtered['Total Amount'].sum():,.0f}")
c2.metric("Avg Order", f"₹{filtered['Total Amount'].mean():,.0f}")
c3.metric("Orders", len(filtered))
c4.metric("Top Category",
          filtered.groupby('Product Category')['Total Amount'].sum().idxmax())

st.divider()

# ── TREND ──────────────────────────────────
st.subheader("📈 Revenue Trend")

trend = filtered.groupby('Date')['Total Amount'].sum().reset_index()

fig = go.Figure()
fig.add_trace(go.Scatter(x=trend['Date'], y=trend['Total Amount']))
fig.update_layout(template="plotly_dark")

st.plotly_chart(fig, width='stretch')

# ── CATEGORY ───────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Category Sales")
    cat = filtered.groupby('Product Category')['Total Amount'].sum()

    fig2 = go.Figure([go.Bar(x=cat.index, y=cat.values)])
    fig2.update_layout(template="plotly_dark")

    st.plotly_chart(fig2, width='stretch')

with col2:
    st.subheader("👥 Customer Type")

    gender = filtered.groupby('Gender')['Total Amount'].sum()

    fig3 = go.Figure([go.Pie(labels=gender.index, values=gender.values)])
    fig3.update_layout(template="plotly_dark")

    st.plotly_chart(fig3, width='stretch')

# ── FORECAST ───────────────────────────────
st.divider()
st.subheader("📈 Sales Forecast (ARIMA)")

fig4 = go.Figure()

fig4.add_trace(go.Scatter(
    x=monthly['Month'], y=monthly['Sales'], name="History"
))

fig4.add_trace(go.Scatter(
    x=arima_fc['Date'], y=arima_fc['ARIMA_Forecast'],
    name="Forecast", line=dict(dash='dash')
))

fig4.update_layout(template="plotly_dark")

st.plotly_chart(fig4, width='stretch')

# ── INSIGHTS ───────────────────────────────
st.divider()
st.subheader("💼 Business Insights")

last = monthly['Sales'].iloc[-3:].mean()
future = arima_fc['ARIMA_Forecast'].mean()

change = ((future - last) / last) * 100

if change > 10:
    st.success(f"📈 Growth Expected: {change:.1f}%")
elif change < -10:
    st.error(f"📉 Decline Expected: {abs(change):.1f}%")
else:
    st.info(f"📊 Stable Trend: {change:.1f}%")

st.info("""
ARIMA provides stable and reliable forecasts,
helping in inventory planning and business strategy.
""")