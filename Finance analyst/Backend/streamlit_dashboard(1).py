# # """
# # Streamlit Dashboard — Retail Sales Forecasting
# # Run: streamlit run streamlit_dashboard.py
# # """

# # import streamlit as st
# # import pandas as pd
# # import numpy as np
# # import plotly.express as px
# # import plotly.graph_objects as go
# # from plotly.subplots import make_subplots

# # # ── Page Config ──────────────────────────────────────────────────────
# # st.set_page_config(
# #     page_title="Retail Sales Forecasting",
# #     page_icon="📈",
# #     layout="wide",
# #     initial_sidebar_state="expanded"
# # )

# # # ── Custom CSS ────────────────────────────────────────────────────────
# # st.markdown("""
# # <style>
# #     .main { background-color: #0f1117; }
# #     .metric-card {
# #         background: #1a1d27;
# #         border: 1px solid #2a2d3a;
# #         border-radius: 10px;
# #         padding: 16px;
# #         text-align: center;
# #     }
# #     .metric-value { font-size: 28px; font-weight: bold; color: #60a5fa; }
# #     .metric-label { font-size: 13px; color: #888; margin-top: 4px; }
# #     .insight-box {
# #         background: #1a1d27;
# #         border-left: 4px solid #34d399;
# #         padding: 12px 16px;
# #         border-radius: 0 8px 8px 0;
# #         margin: 8px 0;
# #     }
# #     .warning-box {
# #         background: #1a1d27;
# #         border-left: 4px solid #f87171;
# #         padding: 12px 16px;
# #         border-radius: 0 8px 8px 0;
# #         margin: 8px 0;
# #     }
# # </style>
# # """, unsafe_allow_html=True)


# # # ── Load Data ─────────────────────────────────────────────────────────
# # @st.cache_data
# # def load_data():
# #     monthly  = pd.read_csv('monthly_data.csv',   parse_dates=['Month'])
# #     cleaned  = pd.read_csv('retail_cleaned.csv',  parse_dates=['Date'])
# #     daily    = pd.read_csv('daily_data.csv',       parse_dates=['Date'])
# #     lstm_fc  = pd.read_csv('lstm_future_forecast.csv',  parse_dates=['Date'])
# #     arima_fc = pd.read_csv('arima_future_forecast.csv', parse_dates=['Date'])
# #     comp     = pd.read_csv('model_comparison.csv')
# #     return monthly, cleaned, daily, lstm_fc, arima_fc, comp

# # monthly, cleaned, daily, lstm_fc, arima_fc, comp = load_data()


# # # ── Sidebar ───────────────────────────────────────────────────────────
# # with st.sidebar:
# #     st.image("https://img.icons8.com/fluency/96/combo-chart.png", width=60)
# #     st.title("Sales Forecasting")
# #     st.markdown("---")

# #     page = st.radio("Navigate", [
# #         "📊 Overview",
# #         "🤖 LSTM Forecast",
# #         "📈 ARIMA Forecast",
# #         "⚖️ Model Comparison",
# #         "💼 Business Insights"
# #     ])

# #     st.markdown("---")
# #     st.markdown("**Dataset Info**")
# #     st.caption(f"Period: Jan–Dec 2023")
# #     st.caption(f"Records: {len(cleaned):,}")
# #     st.caption(f"Daily rows: {len(daily):,}")
# #     st.caption(f"Monthly rows: {len(monthly)}")


# # # ── Page: Overview ────────────────────────────────────────────────────
# # if page == "📊 Overview":
# #     st.title("📊 Retail Sales Overview")

# #     # KPI row
# #     col1, col2, col3, col4 = st.columns(4)
# #     with col1:
# #         st.metric("Total Revenue", f"₹{monthly['Sales'].sum():,.0f}")
# #     with col2:
# #         st.metric("Best Month", monthly.loc[monthly['Sales'].idxmax(), 'Month'].strftime('%b %Y'),
# #                   f"₹{monthly['Sales'].max():,.0f}")
# #     with col3:
# #         st.metric("Avg Monthly Sales", f"₹{monthly['Sales'].mean():,.0f}")
# #     with col4:
# #         mom = monthly['MoM_Growth_%'].iloc[-1]
# #         st.metric("Last MoM Growth", f"{mom:+.1f}%")

# #     st.markdown("---")

# #     # Monthly bar chart
# #     fig = make_subplots(rows=2, cols=2,
# #                         subplot_titles=('Monthly Revenue', 'MoM Growth %',
# #                                         'Category Revenue Share', 'Revenue by Gender'))

# #     # Monthly bar
# #     colors_bar = ['#34d399' if v >= monthly['Sales'].mean() else '#f87171'
# #                   for v in monthly['Sales']]
# #     fig.add_trace(go.Bar(
# #         x=monthly['Month'].dt.strftime('%b %Y'),
# #         y=monthly['Sales'],
# #         marker_color=colors_bar,
# #         name='Monthly Sales'
# #     ), row=1, col=1)
# #     fig.add_trace(go.Scatter(
# #         x=monthly['Month'].dt.strftime('%b %Y'),
# #         y=monthly['Rolling_3M_Avg'],
# #         mode='lines+markers',
# #         line=dict(color='#f59e0b', width=2),
# #         name='3M Rolling Avg'
# #     ), row=1, col=1)

# #     # MoM growth
# #     mom_colors = ['#34d399' if v >= 0 else '#f87171'
# #                   for v in monthly['MoM_Growth_%'].fillna(0)]
# #     fig.add_trace(go.Bar(
# #         x=monthly['Month'].dt.strftime('%b %Y'),
# #         y=monthly['MoM_Growth_%'].fillna(0),
# #         marker_color=mom_colors,
# #         name='MoM Growth %',
# #         showlegend=False
# #     ), row=1, col=2)

# #     # Category pie
# #     cat_rev = cleaned.groupby('Product Category')['Total Amount'].sum().reset_index()
# #     fig.add_trace(go.Pie(
# #         labels=cat_rev['Product Category'],
# #         values=cat_rev['Total Amount'],
# #         hole=0.4,
# #         marker_colors=['#60a5fa', '#34d399', '#f472b6'],
# #         showlegend=False
# #     ), row=2, col=1)

# #     # Gender bar
# #     gender_rev = cleaned.groupby('Gender')['Total Amount'].sum().reset_index()
# #     fig.add_trace(go.Bar(
# #         x=gender_rev['Gender'],
# #         y=gender_rev['Total Amount'],
# #         marker_color=['#60a5fa', '#f472b6'],
# #         showlegend=False
# #     ), row=2, col=2)

# #     fig.update_layout(
# #         height=600,
# #         paper_bgcolor='#0f1117',
# #         plot_bgcolor='#1a1d27',
# #         font_color='white',
# #         title_text="Retail Sales Dashboard 2023"
# #     )
# #     st.plotly_chart(fig, use_container_width=True)


# # # ── Page: LSTM ────────────────────────────────────────────────────────
# # elif page == "🤖 LSTM Forecast":
# #     st.title("🤖 LSTM Model — Daily Forecast")
# #     st.markdown("**Model:** 2 LSTM layers + Dropout + Dense | **Window:** 30 days | **Data:** Daily")

# #     # Load test predictions if available
# #     try:
# #         test_df = pd.read_csv('lstm_test_predictions.csv', parse_dates=['Date'])
# #         col1, col2, col3 = st.columns(3)
# #         mae  = np.mean(np.abs(test_df['Actual_Sales'] - test_df['LSTM_Predicted']))
# #         rmse = np.sqrt(np.mean((test_df['Actual_Sales'] - test_df['LSTM_Predicted'])**2))
# #         mape = np.mean(np.abs((test_df['Actual_Sales'] - test_df['LSTM_Predicted'])
# #                               / (test_df['Actual_Sales'] + 1))) * 100
# #         col1.metric("MAE", f"₹{mae:,.0f}", help="Average daily prediction error")
# #         col2.metric("RMSE", f"₹{rmse:,.0f}", help="Penalizes large errors more")
# #         col3.metric("Accuracy", f"{100-mape:.1f}%", help="100% - MAPE")

# #         # Actual vs predicted
# #         fig = go.Figure()
# #         fig.add_trace(go.Scatter(x=test_df['Date'], y=test_df['Actual_Sales'],
# #                                  name='Actual', line=dict(color='#60a5fa', width=2)))
# #         fig.add_trace(go.Scatter(x=test_df['Date'], y=test_df['LSTM_Predicted'],
# #                                  name='LSTM Predicted',
# #                                  line=dict(color='#f59e0b', width=2, dash='dash')))
# #         fig.update_layout(title='LSTM: Actual vs Predicted (Test Period)',
# #                           paper_bgcolor='#0f1117', plot_bgcolor='#1a1d27',
# #                           font_color='white', height=350)
# #         st.plotly_chart(fig, use_container_width=True)
# #     except:
# #         st.warning("Run notebook 02 first to generate lstm_test_predictions.csv")

# #     # Future forecast
# #     st.subheader("30-Day Future Forecast")
# #     fig2 = go.Figure()
# #     fig2.add_trace(go.Scatter(x=daily['Date'].iloc[-60:], y=daily['Sales'].iloc[-60:],
# #                               name='Historical', line=dict(color='#60a5fa', width=1.5)))
# #     fig2.add_trace(go.Scatter(x=lstm_fc['Date'], y=lstm_fc['LSTM_Forecast'],
# #                               name='LSTM Forecast',
# #                               line=dict(color='#f87171', width=2, dash='dash'),
# #                               mode='lines+markers'))
# #     fig2.add_vline(x=daily['Date'].max(), line_color='gray', line_dash='dot',
# #                    annotation_text='Forecast Start')
# #     fig2.update_layout(title='LSTM — Next 30 Days Forecast',
# #                        paper_bgcolor='#0f1117', plot_bgcolor='#1a1d27',
# #                        font_color='white', height=380)
# #     st.plotly_chart(fig2, use_container_width=True)

# #     st.dataframe(lstm_fc.rename(columns={'LSTM_Forecast': 'Forecasted Sales (₹)'}),
# #                  use_container_width=True)


# # # ── Page: ARIMA ───────────────────────────────────────────────────────
# # elif page == "📈 ARIMA Forecast":
# #     st.title("📈 ARIMA Model — Monthly Forecast")
# #     st.markdown("**Model:** ARIMA(1,d,1) | **Data:** Monthly | **Horizon:** 6 months")

# #     fig = go.Figure()
# #     fig.add_trace(go.Scatter(x=monthly['Month'], y=monthly['Sales'],
# #                              name='Historical', line=dict(color='#60a5fa', width=2),
# #                              mode='lines+markers'))
# #     fig.add_trace(go.Scatter(x=arima_fc['Date'], y=arima_fc['ARIMA_Forecast'],
# #                              name='ARIMA Forecast',
# #                              line=dict(color='#f87171', width=2, dash='dash'),
# #                              mode='lines+markers+text',
# #                              text=[f'₹{v:,.0f}' for v in arima_fc['ARIMA_Forecast']],
# #                              textposition='top center'))
# #     fig.add_vline(x=monthly['Month'].max(), line_color='gray', line_dash='dot')
# #     fig.update_layout(title='ARIMA — 6-Month Revenue Forecast',
# #                       paper_bgcolor='#0f1117', plot_bgcolor='#1a1d27',
# #                       font_color='white', height=420)
# #     st.plotly_chart(fig, use_container_width=True)

# #     st.subheader("Forecast Values")
# #     st.dataframe(arima_fc[['Date', 'ARIMA_Forecast']].rename(
# #         columns={'ARIMA_Forecast': 'Forecasted Revenue (₹)'}
# #     ).style.format({'Forecasted Revenue (₹)': '₹{:,.0f}'}), use_container_width=True)


# # # ── Page: Comparison ──────────────────────────────────────────────────
# # elif page == "⚖️ Model Comparison":
# #     st.title("⚖️ LSTM vs ARIMA — Model Comparison")

# #     st.dataframe(comp, use_container_width=True)

# #     st.markdown("### Which model to use?")
# #     col1, col2 = st.columns(2)
# #     with col1:
# #         st.markdown("""
# #         **Use LSTM when:**
# #         - You have 1+ years of daily data
# #         - Need short-term (daily/weekly) forecasts
# #         - Patterns are complex and non-linear
# #         - You want deep learning on your resume
# #         """)
# #     with col2:
# #         st.markdown("""
# #         **Use ARIMA when:**
# #         - You have monthly/quarterly data
# #         - Need medium-term (monthly) forecasts
# #         - Data is relatively linear
# #         - Interpretability matters to stakeholders
# #         """)

# #     st.info("**For Deloitte interviews:** Say 'I trained both models and selected the one with lower MAPE on test data, ensuring the business gets the most accurate forecast.'")


# # # ── Page: Business Insights ───────────────────────────────────────────
# # elif page == "💼 Business Insights":
# #     st.title("💼 Business Insights & Recommendations")
# #     st.markdown("*This is what sets your project apart — turning predictions into decisions*")

# #     # Forecast direction
# #     last_3m      = monthly['Sales'].iloc[-3:].mean()
# #     arima_avg    = arima_fc['ARIMA_Forecast'].mean()
# #     change_pct   = ((arima_avg - last_3m) / last_3m) * 100

# #     if change_pct > 10:
# #         st.success(f"📈 **Revenue forecast: GROWTH of {change_pct:.1f}%**")
# #         st.markdown("""
# #         <div class='insight-box'>
# #         <b>Recommendation:</b> Revenue is expected to grow next quarter.<br>
# #         → Increase inventory procurement by 10-15%<br>
# #         → Scale marketing budget — higher ROI expected<br>
# #         → Consider expanding to new product lines<br>
# #         → This signals a good time for business expansion
# #         </div>
# #         """, unsafe_allow_html=True)
# #     elif change_pct < -10:
# #         st.error(f"📉 **Revenue forecast: DECLINE of {abs(change_pct):.1f}%**")
# #         st.markdown("""
# #         <div class='warning-box'>
# #         <b>Recommendation:</b> Revenue expected to decline next quarter.<br>
# #         → Reduce inventory orders by 10-15% to avoid overstock<br>
# #         → Launch customer retention programs (loyalty, discounts)<br>
# #         → Cut non-essential operating costs<br>
# #         → Focus on high-margin product categories
# #         </div>
# #         """, unsafe_allow_html=True)
# #     else:
# #         st.info(f"📊 **Revenue forecast: STABLE ({change_pct:+.1f}%)**")

# #     st.markdown("---")

# #     # Category insights
# #     st.subheader("Category Recommendations")
# #     cat_rev = cleaned.groupby('Product Category')['Total Amount'].sum().sort_values(ascending=False)

# #     for i, (cat, rev) in enumerate(cat_rev.items()):
# #         share = rev / cat_rev.sum() * 100
# #         if i == 0:
# #             st.markdown(f"🥇 **{cat}** — ₹{rev:,.0f} ({share:.1f}% share) → **Top performer. Increase stock and visibility.**")
# #         elif i == len(cat_rev) - 1:
# #             st.markdown(f"⚠️ **{cat}** — ₹{rev:,.0f} ({share:.1f}% share) → **Underperforming. Review pricing or run promotions.**")
# #         else:
# #             st.markdown(f"🥈 **{cat}** — ₹{rev:,.0f} ({share:.1f}% share) → Stable. Maintain strategy.")

# #     st.markdown("---")
# #     st.subheader("What This Means for Deloitte")
# #     st.markdown("""
# #     > *"Our LSTM model achieved X% accuracy on daily sales prediction. Based on the forecast,
# #     > revenue is expected to [grow/decline] by Y% next quarter. We recommend adjusting
# #     > inventory levels accordingly and focusing marketing spend on the top-performing
# #     > category. This kind of forward-looking analysis directly supports supply chain
# #     > optimization and financial planning decisions."*

# #     This framing shows:
# #     - ✅ Technical skill (LSTM, ARIMA, MAPE)
# #     - ✅ Business acumen (inventory, cost, planning)
# #     - ✅ Communication (translating data into action)
# #     """)
# """
# Streamlit Dashboard — Retail Sales Forecasting (FINAL VERSION)
# Run: streamlit run streamlit_dashboard.py
# """

# import streamlit as st
# import pandas as pd
# import numpy as np
# import plotly.graph_objects as go
# from plotly.subplots import make_subplots

# # ── Page Config ─────────────────────────────────────────
# st.set_page_config(
#     page_title="Retail Sales Forecasting",
#     page_icon="📈",
#     layout="wide"
# )

# # ── Custom CSS ─────────────────────────────────────────
# st.markdown("""
# <style>
# .main { background-color: #0f1117; }
# </style>
# """, unsafe_allow_html=True)

# # ── Load Data ─────────────────────────────────────────
# @st.cache_data
# def load_data():
#     monthly  = pd.read_csv('../Dataset/monthly_data.csv', parse_dates=['Month'])
#     cleaned  = pd.read_csv('../Dataset/retail_cleaned.csv', parse_dates=['Date'])
#     daily    = pd.read_csv('../Dataset/daily_data.csv', parse_dates=['Date'])
#     lstm_fc  = pd.read_csv('../Dataset/lstm_future_forecast.csv', parse_dates=['Date'])
#     arima_fc = pd.read_csv('../Dataset/arima_future_forecast.csv', parse_dates=['Date'])
#     comp     = pd.read_csv('../Dataset/model_comparison.csv')
#     return monthly, cleaned, daily, lstm_fc, arima_fc, comp

# monthly, cleaned, daily, lstm_fc, arima_fc, comp = load_data()

# # ── Sidebar ─────────────────────────────────────────
# page = st.sidebar.radio("Navigate", [
#     "📊 Overview",
#     "📈 ARIMA Forecast (Final)",
#     "🤖 LSTM (Comparison)",
#     "⚖️ Model Comparison",
#     "💼 Business Insights"
# ])

# # ── Overview ─────────────────────────────────────────
# if page == "📊 Overview":
#     st.title("📊 Retail Sales Overview")

#     col1, col2, col3 = st.columns(3)
#     col1.metric("Total Revenue", f"₹{monthly['Sales'].sum():,.0f}")
#     col2.metric("Avg Monthly", f"₹{monthly['Sales'].mean():,.0f}")
#     col3.metric("Best Month",
#                 monthly.loc[monthly['Sales'].idxmax(), 'Month'].strftime('%b'))

#     fig = go.Figure()
#     fig.add_trace(go.Scatter(
#         x=monthly['Month'], y=monthly['Sales'],
#         mode='lines+markers', name='Revenue'
#     ))
#     fig.update_layout(template="plotly_dark")
#     st.plotly_chart(fig, use_container_width=True)

# # ── ARIMA (FINAL MODEL) ───────────────────────────────
# elif page == "📈 ARIMA Forecast (Final)":
#     st.title("📈 ARIMA Forecast (Final Model)")
    
#     st.success("✅ ARIMA selected as FINAL model (better stability & business interpretability)")

#     fig = go.Figure()

#     fig.add_trace(go.Scatter(
#         x=monthly['Month'], y=monthly['Sales'],
#         name='Historical', mode='lines+markers'
#     ))

#     fig.add_trace(go.Scatter(
#         x=arima_fc['Date'], y=arima_fc['ARIMA_Forecast'],
#         name='Forecast', mode='lines+markers', line=dict(dash='dash')
#     ))

#     fig.update_layout(template="plotly_dark")
#     st.plotly_chart(fig, use_container_width=True)

#     st.dataframe(arima_fc)

# # ── LSTM (COMPARISON ONLY) ────────────────────────────
# elif page == "🤖 LSTM (Comparison)":
#     st.title("🤖 LSTM Model (Comparison Only)")
#     st.warning("⚠️ LSTM used only for comparison — not selected as final model")

#     try:
#         test_df = pd.read_csv('lstm_test_predictions.csv', parse_dates=['Date'])

#         mae = np.mean(np.abs(test_df['Actual_Sales'] - test_df['LSTM_Predicted']))
#         rmse = np.sqrt(np.mean((test_df['Actual_Sales'] - test_df['LSTM_Predicted'])**2))
#         mape = np.mean(np.abs((test_df['Actual_Sales'] - test_df['LSTM_Predicted']) /
#                               test_df['Actual_Sales'].replace(0, np.nan))) * 100

#         col1, col2, col3 = st.columns(3)
#         col1.metric("MAE", f"{mae:,.0f}")
#         col2.metric("RMSE", f"{rmse:,.0f}")
#         col3.metric("MAPE", f"{mape:.2f}%")

#     except:
#         st.warning("Run LSTM notebook first")

# # ── Model Comparison ─────────────────────────────────
# elif page == "⚖️ Model Comparison":
#     st.title("⚖️ Model Comparison")

#     st.dataframe(comp)

#     st.markdown("### 🏆 Final Conclusion")
#     st.success("""
# ARIMA is selected as the final model due to:
# - Lower MAPE (more reliable)
# - Stable predictions
# - Better suitability for business decisions
# """)

# # ── Business Insights ────────────────────────────────
# elif page == "💼 Business Insights":
#     st.title("💼 Business Insights")

#     last_3m = monthly['Sales'].iloc[-3:].mean()
#     arima_avg = arima_fc['ARIMA_Forecast'].mean()

#     change = ((arima_avg - last_3m) / last_3m) * 100

#     if change > 10:
#         st.success(f"📈 Growth expected: {change:.1f}%")
#         st.write("→ Increase inventory and marketing")
#     elif change < -10:
#         st.error(f"📉 Decline expected: {abs(change):.1f}%")
#         st.write("→ Reduce cost and optimize operations")
#     else:
#         st.info(f"📊 Stable trend: {change:.1f}%")

#     st.markdown("### 📊 Strategic Insight")
#     st.info("""
# ARIMA forecasts indicate stable patterns, helping businesses plan inventory
# and reduce operational risks effectively.
# """)

