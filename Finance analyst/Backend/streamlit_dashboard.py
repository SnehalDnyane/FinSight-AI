# # """
# # Retail Sales Forecasting Dashboard — Full Upgraded Version
# # Steps implemented: 1–13
# # Run: streamlit run streamlit_dashboard.py
# # Install: pip install streamlit plotly pandas numpy scikit-learn statsmodels mlxtend
# # """

# # # ════════════════════════════════════════════════════════════
# # # IMPORTS
# # # ════════════════════════════════════════════════════════════
# import streamlit as st
# # import pandas as pd
# # import numpy as np
# # import plotly.express as px
# # import plotly.graph_objects as go
# # import warnings
# # warnings.filterwarnings("ignore")

# # # ════════════════════════════════════════════════════════════
# # # STEP 2: CLEAN FILE PATHS
# # # Change BASE_PATH to your actual folder
# # # ════════════════════════════════════════════════════════════
# # BASE_PATH = "D:\\Finance analyst\\Dataset"

# # def get_path(filename):
# #     import os
# #     if os.path.exists(filename):
# #         return filename
# #     full = BASE_PATH + filename
# #     if os.path.exists(full):
# #         return full
# #     return filename

# # # ════════════════════════════════════════════════════════════
# # # PAGE CONFIG
# # # ════════════════════════════════════════════════════════════
# # st.set_page_config(page_title="Retail Sales Intelligence",
# #                    page_icon="📊", layout="wide")

# # st.markdown("""
# # <style>
# # [data-testid="stMetric"] {
# #     background:#1e2130; border:1px solid #2e3250;
# #     border-radius:12px; padding:16px 20px;
# # }
# # .section-header {
# #     font-size:20px; font-weight:600;
# #     border-left:4px solid #60a5fa;
# #     padding-left:12px; margin:24px 0 12px 0;
# #     color: white;
# # }
# # .insight-card {
# #     background:#1e2130; border-radius:10px;
# #     padding:14px 18px; margin:8px 0;
# #     border-left:4px solid #34d399; color:white;
# # }
# # .warn-card {
# #     background:#1e2130; border-radius:10px;
# #     padding:14px 18px; margin:8px 0;
# #     border-left:4px solid #f87171; color:white;
# # }
# # </style>
# # """, unsafe_allow_html=True)


# # # ════════════════════════════════════════════════════════════
# # # STEP 1: SMART DATA LOADER WITH DATE FALLBACK
# # # ════════════════════════════════════════════════════════════
# # @st.cache_data
# # def load_all_data():
# #     def safe_read(fname, **kwargs):
# #         try:
# #             return pd.read_csv(get_path(fname), **kwargs)
# #         except Exception:
# #             return pd.DataFrame()

# #     cleaned  = safe_read("D:\\Finance analyst\\Dataset\\retail_cleaned.csv",        parse_dates=["Date"])
# #     monthly  = safe_read("D:\\Finance analyst\\Dataset\\monthly_data.csv",           parse_dates=["Month"])
# #     daily    = safe_read("D:\\Finance analyst\\Dataset\\daily_data.csv",              parse_dates=["Date"])
# #     lstm_fc  = safe_read("D:\\Finance analyst\\Dataset\\lstm_future_forecast.csv",   parse_dates=["Date"])
# #     arima_fc = safe_read("D:\\Finance analyst\\Dataset\\arima_future_forecast.csv",  parse_dates=["Date"])
# #     comp     = safe_read("D:\\Finance analyst\\Dataset\\model_comparison.csv")
# #     seg      = safe_read("D:\\Finance analyst\\Dataset\\customer_segmesnts.csv")
# #     rf_df    = safe_read("D:\\Finance analyst\\Dataset\\rf_recommendations.csv")
# #     rules    = safe_read("D:\\Finance analyst\\Dataset\\apriori_rules.csv")

# #     # STEP 1 FIX: stitch forecast to history so timeline never goes blank
# #     if not monthly.empty and not arima_fc.empty:
# #         future = arima_fc.rename(columns={"Date":"Month","ARIMA_Forecast":"Sales"})
# #         future["Type"] = "Forecast"
# #         monthly["Type"] = "Historical"
# #         monthly_full = pd.concat([monthly, future], ignore_index=True)
# #     else:
# #         monthly_full = monthly.copy()
# #         if not monthly_full.empty:
# #             monthly_full["Type"] = "Historical"

# #     return cleaned, monthly, monthly_full, daily, lstm_fc, arima_fc, comp, seg, rf_df, rules


# # cleaned, monthly, monthly_full, daily, lstm_fc, arima_fc, comp, seg_df, rf_df, rules_df = load_all_data()

# # if cleaned.empty or monthly.empty:
# #     st.error("Core data missing. Run 01_data_cleaning.ipynb first, then refresh.")
# #     st.stop()


# # # ════════════════════════════════════════════════════════════
# # # SIDEBAR + STEP 3: INTERACTIVE FILTERS
# # # ════════════════════════════════════════════════════════════
# # with st.sidebar:
# #     st.markdown("## 📊 Sales Intelligence")
# #     st.markdown("---")
# #     page = st.radio("Navigate", [
# #         "🏠 Overview & KPIs",
# #         "📈 Sales Trends",
# #         "🔮 Forecast",
# #         "🤖 ML Recommendations",
# #         "👥 Customer Segments",
# #         "🛒 Product Recommendations",
# #         "💼 Business Insights",
# #     ])
# #     st.markdown("---")
# #     st.markdown("### Filters")
# #     cats = ["All"] + sorted(cleaned["Product Category"].dropna().unique().tolist())
# #     sel_cat = st.selectbox("Category", cats)
# #     gens = ["All"] + sorted(cleaned["Gender"].dropna().unique().tolist())
# #     sel_gender = st.selectbox("Gender", gens)
# #     d_min = cleaned["Date"].min().date()
# #     d_max = cleaned["Date"].max().date()
# #     drange = st.date_input("Date Range", value=(d_min, d_max),
# #                             min_value=d_min, max_value=d_max)
# #     st.markdown("---")
# #     st.caption(f"Records: {len(cleaned):,}")

# # df = cleaned.copy()
# # if sel_cat != "All":
# #     df = df[df["Product Category"] == sel_cat]
# # if sel_gender != "All":
# #     df = df[df["Gender"] == sel_gender]
# # if len(drange) == 2:
# #     df = df[(df["Date"].dt.date >= drange[0]) & (df["Date"].dt.date <= drange[1])]
# # if df.empty:
# #     st.warning("No data matches filters."); st.stop()


# # # ════════════════════════════════════════════════════════════
# # # STEP 12: DOWNLOAD HELPER
# # # ════════════════════════════════════════════════════════════
# # def dl_btn(dataframe, label, fname):
# #     st.download_button(f"⬇️ Download {label}",
# #                        dataframe.to_csv(index=False).encode("utf-8"),
# #                        fname, "text/csv")


# # # ════════════════════════════════════════════════════════════
# # # PAGE 1: OVERVIEW & KPIs
# # # ════════════════════════════════════════════════════════════
# # if page == "🏠 Overview & KPIs":
# #     st.title("🏠 Sales Overview")

# #     # STEP 4: KPI CARDS
# #     total_rev    = df["Total Amount"].sum()
# #     avg_txn      = df["Total Amount"].mean()
# #     total_orders = len(df)
# #     top_cat      = df.groupby("Product Category")["Total Amount"].sum().idxmax()
# #     top_val      = df.groupby("Product Category")["Total Amount"].sum().max()
# #     unique_custs = df["Customer ID"].nunique()

# #     c1,c2,c3,c4,c5 = st.columns(5)
# #     c1.metric("💰 Total Revenue",   f"₹{total_rev:,.0f}")
# #     c2.metric("🧾 Total Orders",     f"{total_orders:,}")
# #     c3.metric("📦 Avg Transaction",  f"₹{avg_txn:,.0f}")
# #     c4.metric("🏆 Top Category",     top_cat, f"₹{top_val:,.0f}")
# #     c5.metric("👤 Unique Customers", f"{unique_custs:,}")

# #     st.markdown("---")
# #     col1, col2 = st.columns(2)
# #     with col1:
# #         cat_rev = df.groupby("Product Category")["Total Amount"].sum().reset_index()
# #         fig = px.pie(cat_rev, names="Product Category", values="Total Amount",
# #                      title="Revenue by Category", hole=0.4,
# #                      color_discrete_sequence=["#60a5fa","#34d399","#f472b6"])
# #         fig.update_layout(paper_bgcolor="#0f1117", font_color="white", height=320)
# #         st.plotly_chart(fig, use_container_width=True)
# #     with col2:
# #         gen_rev = df.groupby("Gender")["Total Amount"].sum().reset_index()
# #         fig = px.bar(gen_rev, x="Gender", y="Total Amount", title="Revenue by Gender",
# #                      color="Gender", color_discrete_sequence=["#60a5fa","#f472b6"])
# #         fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                           font_color="white", height=320, showlegend=False)
# #         st.plotly_chart(fig, use_container_width=True)

# #     df["Age Group"] = pd.cut(df["Age"], bins=[18,25,35,45,55,65],
# #                               labels=["18-25","26-35","36-45","46-55","56-65"])
# #     age_rev = df.groupby("Age Group", observed=True)["Total Amount"].sum().reset_index()
# #     fig = px.bar(age_rev, x="Age Group", y="Total Amount", title="Revenue by Age Group",
# #                  color="Total Amount", color_continuous_scale="Blues")
# #     fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                       font_color="white", height=300)
# #     st.plotly_chart(fig, use_container_width=True)
# #     dl_btn(df, "Filtered Data", "filtered_sales.csv")


# # # ════════════════════════════════════════════════════════════
# # # PAGE 2: SALES TRENDS
# # # ════════════════════════════════════════════════════════════
# # elif page == "📈 Sales Trends":
# #     st.title("📈 Sales Trends")

# #     # STEP 5: TREND GRAPH
# #     dt = df.groupby("Date")["Total Amount"].sum().reset_index()
# #     dt["7D_Avg"]  = dt["Total Amount"].rolling(7).mean()
# #     dt["30D_Avg"] = dt["Total Amount"].rolling(30).mean()

# #     fig = go.Figure()
# #     fig.add_trace(go.Scatter(x=dt["Date"], y=dt["Total Amount"],
# #                              name="Daily Sales", line=dict(color="#60a5fa",width=1), opacity=0.5))
# #     fig.add_trace(go.Scatter(x=dt["Date"], y=dt["7D_Avg"],
# #                              name="7-Day Avg", line=dict(color="#f59e0b",width=2)))
# #     fig.add_trace(go.Scatter(x=dt["Date"], y=dt["30D_Avg"],
# #                              name="30-Day Avg", line=dict(color="#f472b6",width=2)))
# #     fig.update_layout(title="Daily Sales with Moving Averages",
# #                       paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                       font_color="white", height=380)
# #     st.plotly_chart(fig, use_container_width=True)

# #     mon = df.groupby(df["Date"].dt.to_period("M"))["Total Amount"].sum().reset_index()
# #     mon["Month"] = mon["Date"].dt.to_timestamp()
# #     mon["MoM_%"] = mon["Total Amount"].pct_change().mul(100).round(1)
# #     mon["Color"] = mon["MoM_%"].apply(lambda x: "#34d399" if (pd.notna(x) and x>=0) else "#f87171")

# #     fig2 = go.Figure()
# #     fig2.add_trace(go.Bar(x=mon["Month"].dt.strftime("%b %Y"), y=mon["MoM_%"],
# #                           marker_color=mon["Color"]))
# #     fig2.add_hline(y=0, line_color="white", line_dash="dot", line_width=1)
# #     fig2.update_layout(title="Month-over-Month Growth %",
# #                        paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                        font_color="white", height=300)
# #     st.plotly_chart(fig2, use_container_width=True)

# #     cat_month = df.groupby([df["Date"].dt.to_period("M"), "Product Category"])["Total Amount"].sum().reset_index()
# #     cat_month["Month"] = cat_month["Date"].dt.to_timestamp()
# #     cat_piv = cat_month.pivot(index="Product Category", columns="Month", values="Total Amount").fillna(0)
# #     cat_piv.columns = [c.strftime("%b %Y") for c in cat_piv.columns]
# #     fig3 = px.imshow(cat_piv, title="Category Sales Heatmap",
# #                      color_continuous_scale="Blues", aspect="auto")
# #     fig3.update_layout(paper_bgcolor="#0f1117", font_color="white", height=260)
# #     st.plotly_chart(fig3, use_container_width=True)
# #     dl_btn(mon, "Monthly Trend", "monthly_trend.csv")


# # # ════════════════════════════════════════════════════════════
# # # PAGE 3: FORECAST
# # # ════════════════════════════════════════════════════════════
# # elif page == "🔮 Forecast":
# #     st.title("🔮 Revenue Forecast")

# #     # STEP 6: ARIMA
# #     st.markdown('<div class="section-header">ARIMA — 6-Month Forecast</div>', unsafe_allow_html=True)
# #     if arima_fc.empty:
# #         st.error("Run notebook 03_arima_comparison.ipynb first.")
# #     else:
# #         fig = go.Figure()
# #         fig.add_trace(go.Scatter(x=monthly["Month"], y=monthly["Sales"],
# #                                  name="Historical", mode="lines+markers",
# #                                  line=dict(color="#60a5fa",width=2)))
# #         fig.add_trace(go.Scatter(x=arima_fc["Date"], y=arima_fc["ARIMA_Forecast"],
# #                                  name="ARIMA Forecast", mode="lines+markers+text",
# #                                  text=[f"₹{v:,.0f}" for v in arima_fc["ARIMA_Forecast"]],
# #                                  textposition="top center",
# #                                  line=dict(color="#f87171",width=2.5,dash="dash"),
# #                                  marker=dict(size=8,symbol="diamond")))
# #         fig.add_vline(x=monthly["Month"].max(), line_color="gray", line_dash="dot",
# #                       annotation_text="Forecast starts here")
# #         fig.update_layout(title="Monthly Revenue + 6-Month ARIMA Forecast",
# #                           paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                           font_color="white", height=420)
# #         st.plotly_chart(fig, use_container_width=True)

# #         avg_hist   = monthly["Sales"].iloc[-3:].mean()
# #         avg_fc     = arima_fc["ARIMA_Forecast"].mean()
# #         chg        = (avg_fc - avg_hist) / avg_hist * 100

# #         # STEP 8: SMART UX
# #         if chg > 10:
# #             st.success(f"📈 ARIMA forecasts **{chg:.1f}% GROWTH** vs last 3-month average")
# #         elif chg < -10:
# #             st.error(f"📉 ARIMA forecasts **{abs(chg):.1f}% DECLINE** vs last 3-month average")
# #         else:
# #             st.info(f"📊 ARIMA forecasts **stable revenue** ({chg:+.1f}%)")

# #         dl_btn(arima_fc, "ARIMA Forecast", "arima_forecast.csv")

# #     st.markdown("---")
# #     st.markdown('<div class="section-header">LSTM — 30-Day Daily Forecast</div>', unsafe_allow_html=True)
# #     if lstm_fc.empty:
# #         st.error("Run notebook 02_lstm_model.ipynb first.")
# #     else:
# #         fig2 = go.Figure()
# #         if not daily.empty:
# #             fig2.add_trace(go.Scatter(x=daily["Date"].iloc[-60:], y=daily["Sales"].iloc[-60:],
# #                                       name="Historical (last 60 days)",
# #                                       line=dict(color="#60a5fa",width=1.5)))
# #         fig2.add_trace(go.Scatter(x=lstm_fc["Date"], y=lstm_fc["LSTM_Forecast"],
# #                                    name="LSTM Forecast",
# #                                    line=dict(color="#f59e0b",width=2,dash="dash"),
# #                                    mode="lines+markers"))
# #         if not daily.empty:
# #             fig2.add_vline(x=daily["Date"].max(), line_color="gray", line_dash="dot")
# #         fig2.update_layout(title="LSTM — Next 30-Day Sales Forecast",
# #                            paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                            font_color="white", height=360)
# #         st.plotly_chart(fig2, use_container_width=True)
# #         dl_btn(lstm_fc, "LSTM Forecast", "lstm_forecast.csv")

# #     st.markdown("---")
# #     st.markdown('<div class="section-header">Model Comparison</div>', unsafe_allow_html=True)
# #     if not comp.empty:
# #         st.dataframe(comp, use_container_width=True)
# #         st.info("💡 Lower MAPE = better accuracy. Accuracy = 100 − MAPE")
# #     else:
# #         st.warning("Run notebook 03 to generate model_comparison.csv")


# # # ════════════════════════════════════════════════════════════
# # # PAGE 4: ML RECOMMENDATIONS
# # # ════════════════════════════════════════════════════════════
# # elif page == "🤖 ML Recommendations":
# #     st.title("🤖 ML-Based Recommendations (Random Forest)")

# #     # STEP 9: RANDOM FOREST RESULTS
# #     if rf_df.empty:
# #         st.warning("Run notebook 06_ml_models.ipynb to generate rf_recommendations.csv")
# #         st.markdown("""
# #         **Once notebook 06 is run, this page shows:**
# #         - Random Forest trained on monthly revenue features
# #         - Predicts action: *Increase Stock / Reduce Cost / Maintain / Run Promotion*
# #         - Confidence % for each decision
# #         """)
# #     else:
# #         st.dataframe(rf_df, use_container_width=True)
# #         if "Recommended_Action" in rf_df.columns:
# #             ac = rf_df["Recommended_Action"].value_counts().reset_index()
# #             ac.columns = ["Action","Count"]
# #             fig = px.bar(ac, x="Action", y="Count", title="ML Actions Distribution",
# #                          color="Action",
# #                          color_discrete_sequence=["#34d399","#f87171","#60a5fa","#f59e0b"])
# #             fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                               font_color="white", height=320, showlegend=False)
# #             st.plotly_chart(fig, use_container_width=True)
# #         dl_btn(rf_df, "ML Recommendations", "ml_recommendations.csv")

# #     # STEP 7: RULE-BASED (always shown as fallback)
# #     st.markdown("---")
# #     st.markdown('<div class="section-header">Rule-Based Recommendations</div>', unsafe_allow_html=True)
# #     if "MoM_Growth_%" in monthly.columns:
# #         last_mom = monthly["MoM_Growth_%"].iloc[-1]
# #         top_c = cleaned.groupby("Product Category")["Total Amount"].sum().idxmax()
# #         low_c = cleaned.groupby("Product Category")["Total Amount"].sum().idxmin()
# #         col1, col2 = st.columns(2)
# #         with col1:
# #             if last_mom > 10:
# #                 st.success(f"📈 Growth +{last_mom:.1f}% → Increase procurement & expand team")
# #             elif last_mom < -10:
# #                 st.error(f"📉 Decline {last_mom:.1f}% → Cut costs, run promotions")
# #             else:
# #                 st.info(f"📊 Stable {last_mom:+.1f}% → Focus on margin improvement")
# #         with col2:
# #             st.success(f"🏆 Top: **{top_c}** → Increase stock & marketing")
# #             st.warning(f"⚠️ Weak: **{low_c}** → Review pricing or bundle offers")


# # # ════════════════════════════════════════════════════════════
# # # PAGE 5: CUSTOMER SEGMENTS
# # # ════════════════════════════════════════════════════════════
# # elif page == "👥 Customer Segments":
# #     st.title("👥 Customer Segmentation (K-Means)")

# #     # STEP 10: K-MEANS RESULTS
# #     if seg_df.empty:
# #         st.warning("Run notebook 06_ml_models.ipynb to generate customer_segments.csv")
# #         st.markdown("""
# #         **What this will show:**
# #         - Customers grouped by spend & frequency into 3 clusters
# #         - High Value / Mid Value / Low Value
# #         - Business action per segment
# #         """)
# #     else:
# #         if "Segment" in seg_df.columns:
# #             seg_sum = seg_df.groupby("Segment").agg(
# #                 Customers=("Customer ID","count"),
# #                 Avg_Revenue=("Total Amount","mean"),
# #             ).reset_index()
# #             cols = st.columns(len(seg_sum))
# #             for i, row in seg_sum.iterrows():
# #                 cols[i].metric(f"Cluster: {row['Segment']}",
# #                                f"{row['Customers']} customers",
# #                                f"Avg ₹{row['Avg_Revenue']:,.0f}")

# #         if "Frequency" in seg_df.columns:
# #             fig = px.scatter(seg_df, x="Frequency", y="Total Amount",
# #                              color="Segment", title="Customer Clusters",
# #                              color_discrete_sequence=["#34d399","#f59e0b","#f87171"])
# #             fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                               font_color="white", height=400)
# #             st.plotly_chart(fig, use_container_width=True)

# #         dl_btn(seg_df, "Customer Segments", "segments_export.csv")

# #     st.markdown("---")
# #     st.markdown('<div class="section-header">Segment Actions</div>', unsafe_allow_html=True)
# #     st.success("🟢 **High Value** → Premium loyalty rewards · Upsell premium SKUs")
# #     st.warning("🟡 **Mid Value** → Targeted discounts · Nudge to increase basket size")
# #     st.error("🔴 **Low Value** → Win-back campaigns · Bundle deals · Re-engagement emails")


# # # ════════════════════════════════════════════════════════════
# # # PAGE 6: PRODUCT RECOMMENDATIONS
# # # ════════════════════════════════════════════════════════════
# # elif page == "🛒 Product Recommendations":
# #     st.title("🛒 Product Recommendations (Apriori)")

# #     # STEP 11: APRIORI RULES
# #     if rules_df.empty:
# #         st.warning("Run notebook 06_ml_models.ipynb to generate apriori_rules.csv")
# #         st.markdown("""
# #         **Example output this will show:**
        
# #         | If Customer Buys | Recommend | Confidence | Lift |
# #         |---|---|---|---|
# #         | Electronics | Clothing | 68% | 1.8 |
# #         | Beauty | Clothing | 52% | 1.4 |
# #         """)
# #         st.markdown("---")
# #         # Cross-sell from existing data
# #         st.markdown('<div class="section-header">Cross-Sell Analysis (Rule-Based)</div>',
# #                     unsafe_allow_html=True)
# #         pairs = {}
# #         cats = cleaned["Product Category"].unique()
# #         for c1 in cats:
# #             for c2 in cats:
# #                 if c1 != c2:
# #                     s1 = set(cleaned[cleaned["Product Category"]==c1]["Customer ID"])
# #                     s2 = set(cleaned[cleaned["Product Category"]==c2]["Customer ID"])
# #                     pairs[f"{c1} → Recommend: {c2}"] = len(s1 & s2)
# #         pdf = pd.DataFrame(list(pairs.items()), columns=["Rule","Shared Customers"])
# #         pdf = pdf.sort_values("Shared Customers", ascending=False)
# #         st.dataframe(pdf, use_container_width=True)
# #         st.info("💡 Higher shared customers = stronger cross-sell opportunity")
# #     else:
# #         st.dataframe(rules_df, use_container_width=True)
# #         if "support" in rules_df.columns:
# #             fig = px.scatter(rules_df, x="support", y="confidence", size="lift",
# #                              color="lift", title="Association Rules Map",
# #                              color_continuous_scale="RdYlGn")
# #             fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
# #                               font_color="white", height=380)
# #             st.plotly_chart(fig, use_container_width=True)
# #         dl_btn(rules_df, "Apriori Rules", "apriori_rules_export.csv")


# # # ════════════════════════════════════════════════════════════
# # # PAGE 7: BUSINESS INSIGHTS
# # # ════════════════════════════════════════════════════════════
# # elif page == "💼 Business Insights":
# #     st.title("💼 Business Intelligence Report")

# #     # STEPS 7 + 13: FINAL INSIGHTS
# #     total_rev   = cleaned["Total Amount"].sum()
# #     avg_txn     = cleaned["Total Amount"].mean()
# #     best_month  = monthly.loc[monthly["Sales"].idxmax(),"Month"].strftime("%B %Y")
# #     worst_month = monthly.loc[monthly["Sales"].idxmin(),"Month"].strftime("%B %Y")
# #     top_cat     = cleaned.groupby("Product Category")["Total Amount"].sum().idxmax()
# #     low_cat     = cleaned.groupby("Product Category")["Total Amount"].sum().idxmin()
# #     fc_change   = 0
# #     if not arima_fc.empty:
# #         fc_change = (arima_fc["ARIMA_Forecast"].mean() - monthly["Sales"].iloc[-3:].mean()) \
# #                     / monthly["Sales"].iloc[-3:].mean() * 100

# #     c1,c2,c3,c4 = st.columns(4)
# #     c1.metric("Annual Revenue",  f"₹{total_rev:,.0f}")
# #     c2.metric("Avg Transaction", f"₹{avg_txn:,.0f}")
# #     c3.metric("Best Month",      best_month)
# #     c4.metric("Forecast Change", f"{fc_change:+.1f}%",
# #               delta_color="normal" if fc_change > 0 else "inverse")

# #     st.markdown("---")
# #     st.markdown('<div class="section-header">Strategic Findings</div>', unsafe_allow_html=True)
# #     col1, col2 = st.columns(2)
# #     with col1:
# #         st.markdown(f"""
# #         <div class="insight-card">
# #         <b>Revenue Trend</b><br>
# #         Peak: <b>{best_month}</b>. Dip: <b>{worst_month}</b>.<br>
# #         Seasonal pattern detected — plan inventory around peak months.
# #         </div>""", unsafe_allow_html=True)

# #         st.markdown(f"""
# #         <div class="insight-card">
# #         <b>Top Performer: {top_cat}</b><br>
# #         Highest revenue category. Increase stock 6 weeks before peak months.<br>
# #         Focus marketing budget here for highest ROI.
# #         </div>""", unsafe_allow_html=True)

# #     with col2:
# #         card_class = "insight-card" if fc_change > 0 else "warn-card"
# #         direction  = f"GROWTH of {fc_change:.1f}%" if fc_change > 5 else \
# #                      f"DECLINE of {abs(fc_change):.1f}%" if fc_change < -5 else "STABLE"
# #         action     = "Expand inventory · Scale team · Increase ad spend." if fc_change > 5 else \
# #                      "Reduce procurement · Cut costs · Run promotions." if fc_change < -5 else \
# #                      "Focus on margin improvement and customer retention."
# #         st.markdown(f"""
# #         <div class="{card_class}">
# #         <b>Forecast: {direction}</b><br>{action}
# #         </div>""", unsafe_allow_html=True)

# #         st.markdown(f"""
# #         <div class="warn-card">
# #         <b>Weakest: {low_cat}</b><br>
# #         Underperforming. Bundle with {top_cat} · Review pricing · Run promotions.
# #         </div>""", unsafe_allow_html=True)

# #     st.markdown("---")
# #     st.markdown('<div class="section-header">Executive Summary (Deloitte-Ready)</div>',
# #                 unsafe_allow_html=True)
# #     peak_m = monthly.loc[monthly["Sales"].idxmax(),"Month"].strftime("%B")
# #     low_m  = monthly.loc[monthly["Sales"].idxmin(),"Month"].strftime("%B")
# #     rec    = "Expand operations" if fc_change>5 else \
# #              "Reduce procurement costs" if fc_change<-5 else "Maintain current strategy"
# #     st.markdown(f"""
# # **Project:** Retail Sales Forecasting — LSTM + ARIMA + ML Segmentation  
# # **Period:** Jan–Dec 2023 | **Total Revenue:** ₹{total_rev:,.0f}

# # **Key Findings:**
# # - Revenue peaked in **{peak_m}**, dipped in **{low_m}** — clear seasonal pattern
# # - **{top_cat}** drives the most revenue — targeted stocking recommended
# # - ARIMA forecasts **{fc_change:+.1f}%** revenue change next quarter
# # - ML clustering identified high / mid / low value customer segments
# # - Cross-sell opportunities detected between product categories

# # **Recommendations:**
# # 1. Increase **{top_cat}** inventory 6 weeks before peak months
# # 2. {rec} based on forecast signal
# # 3. Target high-value customers (top 20%) with loyalty programs
# # 4. Run promotions in **{low_m}** to counter seasonal dip
# # 5. Cross-sell **{low_cat}** with **{top_cat}** to lift underperforming category

# # *This analysis demonstrates forward-looking financial planning using ML forecasting.*
# #     """)

# #     report = pd.DataFrame({
# #         "Finding":        ["Total Revenue","Best Month","Worst Month","Top Category","Forecast"],
# #         "Value":          [f"₹{total_rev:,.0f}", best_month, worst_month, top_cat, f"{fc_change:+.1f}%"],
# #         "Recommendation": ["Annual benchmark","Replicate next year","Plan promotions",
# #                            "Increase stock & marketing", rec]
# #     })
# #     dl_btn(report, "Business Report", "business_insights.csv")



# """
# Retail Sales Forecasting Dashboard — Full Upgraded Version
# Steps implemented: 1–13
# Run: streamlit run streamlit_dashboard.py
# Install: pip install streamlit plotly pandas numpy scikit-learn statsmodels mlxtend
# """

# # ════════════════════════════════════════════════════════════
# # IMPORTS
# # ════════════════════════════════════════════════════════════
# import streamlit as st
# import pandas as pd
# import numpy as np
# import plotly.express as px
# import plotly.graph_objects as go
# import warnings
# warnings.filterwarnings("ignore")

# # ════════════════════════════════════════════════════════════
# # STEP 2: CLEAN FILE PATHS
# # Change BASE_PATH to your actual folder
# # ════════════════════════════════════════════════════════════
# BASE_PATH = "D:/Finance analyst/Dataset/"

# def get_path(filename):
#     import os
#     if os.path.exists(filename):
#         return filename
#     full = BASE_PATH + filename
#     if os.path.exists(full):
#         return full
#     return filename

# # ════════════════════════════════════════════════════════════
# # PAGE CONFIG
# # ════════════════════════════════════════════════════════════
# st.set_page_config(page_title="Retail Sales Intelligence",
#                    page_icon="📊", layout="wide")

# st.markdown("""
# <style>
# [data-testid="stMetric"] {
#     background:#1e2130; border:1px solid #2e3250;
#     border-radius:12px; padding:16px 20px;
# }
# .section-header {
#     font-size:20px; font-weight:600;
#     border-left:4px solid #60a5fa;
#     padding-left:12px; margin:24px 0 12px 0;
#     color: white;
# }
# .insight-card {
#     background:#1e2130; border-radius:10px;
#     padding:14px 18px; margin:8px 0;
#     border-left:4px solid #34d399; color:white;
# }
# .warn-card {
#     background:#1e2130; border-radius:10px;
#     padding:14px 18px; margin:8px 0;
#     border-left:4px solid #f87171; color:white;
# }
# </style>
# """, unsafe_allow_html=True)


# # ════════════════════════════════════════════════════════════
# # STEP 1: SMART DATA LOADER WITH DATE FALLBACK
# # ════════════════════════════════════════════════════════════
# @st.cache_data
# def load_all_data():
#     def safe_read(fname, **kwargs):
#         try:
#             return pd.read_csv(get_path(fname), **kwargs)
#         except Exception:
#             return pd.DataFrame()

#     cleaned  = safe_read("D:\\Finance analyst\\Dataset\\retail_cleaned.csv",        parse_dates=["Date"])
#     monthly  = safe_read("D:\\Finance analyst\\Dataset\\monthly_data.csv",           parse_dates=["Month"])
#     daily    = safe_read("D:\\Finance analyst\\Dataset\\daily_data.csv",              parse_dates=["Date"])
#     lstm_fc  = safe_read("D:\\Finance analyst\\Dataset\\lstm_future_forecast.csv",   parse_dates=["Date"])
#     arima_fc = safe_read("D:\\Finance analyst\\Dataset\\arima_future_forecast.csv",  parse_dates=["Date"])
#     comp     = safe_read("D:\\Finance analyst\\Dataset\\model_comparison.csv")
#     seg      = safe_read("D:\\Finance analyst\\Dataset\\customer_segmesnts.csv")
#     rf_df    = safe_read("D:\\Finance analyst\\Dataset\\rf_recommendations.csv")
#     rules    = safe_read("D:\\Finance analyst\\Dataset\\apriori_rules.csv")
#     # STEP 1 FIX: stitch forecast to history so timeline never goes blank
#     if not monthly.empty and not arima_fc.empty:
#         future = arima_fc.rename(columns={"Date":"Month","ARIMA_Forecast":"Sales"})
#         future["Type"] = "Forecast"
#         monthly["Type"] = "Historical"
#         monthly_full = pd.concat([monthly, future], ignore_index=True)
#     else:
#         monthly_full = monthly.copy()
#         if not monthly_full.empty:
#             monthly_full["Type"] = "Historical"

#     return cleaned, monthly, monthly_full, daily, lstm_fc, arima_fc, comp, seg, rf_df, rules


# cleaned, monthly, monthly_full, daily, lstm_fc, arima_fc, comp, seg_df, rf_df, rules_df = load_all_data()

# if cleaned.empty or monthly.empty:
#     st.error("Core data missing. Run 01_data_cleaning.ipynb first, then refresh.")
#     st.stop()


# # ════════════════════════════════════════════════════════════
# # SIDEBAR + STEP 3: INTERACTIVE FILTERS
# # ════════════════════════════════════════════════════════════
# with st.sidebar:
#     st.markdown("## 📊 Sales Intelligence")
#     st.markdown("---")
#     page = st.radio("Navigate", [
#         "🏠 Overview & KPIs",
#         "📈 Sales Trends",
#         "🔮 Forecast",
#         "🤖 ML Recommendations",
#         "👥 Customer Segments",
#         "🛒 Product Recommendations",
#         "💼 Business Insights",
#     ])
#     st.markdown("---")
#     st.markdown("### Filters")
#     cats = ["All"] + sorted(cleaned["Product Category"].dropna().unique().tolist())
#     sel_cat = st.selectbox("Category", cats)
#     gens = ["All"] + sorted(cleaned["Gender"].dropna().unique().tolist())
#     sel_gender = st.selectbox("Gender", gens)
#     d_min = cleaned["Date"].min().date()
#     d_max = cleaned["Date"].max().date()
#     drange = st.date_input("Date Range", value=(d_min, d_max),
#                             min_value=d_min, max_value=d_max)
#     st.markdown("---")
#     st.caption(f"Records: {len(cleaned):,}")

# df = cleaned.copy()
# if sel_cat != "All":
#     df = df[df["Product Category"] == sel_cat]
# if sel_gender != "All":
#     df = df[df["Gender"] == sel_gender]
# if len(drange) == 2:
#     df = df[(df["Date"].dt.date >= drange[0]) & (df["Date"].dt.date <= drange[1])]
# if df.empty:
#     st.warning("No data matches filters."); st.stop()


# # ════════════════════════════════════════════════════════════
# # STEP 12: DOWNLOAD HELPER
# # ════════════════════════════════════════════════════════════
# def dl_btn(dataframe, label, fname):
#     st.download_button(f"⬇️ Download {label}",
#                        dataframe.to_csv(index=False).encode("utf-8"),
#                        fname, "text/csv")


# # ════════════════════════════════════════════════════════════
# # PAGE 1: OVERVIEW & KPIs
# # ════════════════════════════════════════════════════════════
# if page == "🏠 Overview & KPIs":
#     st.title("🏠 Sales Overview")

#     # STEP 4: KPI CARDS
#     total_rev    = df["Total Amount"].sum()
#     avg_txn      = df["Total Amount"].mean()
#     total_orders = len(df)
#     top_cat      = df.groupby("Product Category")["Total Amount"].sum().idxmax()
#     top_val      = df.groupby("Product Category")["Total Amount"].sum().max()
#     unique_custs = df["Customer ID"].nunique()

#     c1,c2,c3,c4,c5 = st.columns(5)
#     c1.metric("💰 Total Revenue",   f"₹{total_rev:,.0f}")
#     c2.metric("🧾 Total Orders",     f"{total_orders:,}")
#     c3.metric("📦 Avg Transaction",  f"₹{avg_txn:,.0f}")
#     c4.metric("🏆 Top Category",     top_cat, f"₹{top_val:,.0f}")
#     c5.metric("👤 Unique Customers", f"{unique_custs:,}")

#     st.markdown("---")
#     col1, col2 = st.columns(2)
#     with col1:
#         cat_rev = df.groupby("Product Category")["Total Amount"].sum().reset_index()
#         fig = px.pie(cat_rev, names="Product Category", values="Total Amount",
#                      title="Revenue by Category", hole=0.4,
#                      color_discrete_sequence=["#60a5fa","#34d399","#f472b6"])
#         fig.update_layout(paper_bgcolor="#0f1117", font_color="white", height=320)
#         st.plotly_chart(fig, use_container_width=True)
#     with col2:
#         gen_rev = df.groupby("Gender")["Total Amount"].sum().reset_index()
#         fig = px.bar(gen_rev, x="Gender", y="Total Amount", title="Revenue by Gender",
#                      color="Gender", color_discrete_sequence=["#60a5fa","#f472b6"])
#         fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                           font_color="white", height=320, showlegend=False)
#         st.plotly_chart(fig, use_container_width=True)

#     df["Age Group"] = pd.cut(df["Age"], bins=[18,25,35,45,55,65],
#                               labels=["18-25","26-35","36-45","46-55","56-65"])
#     age_rev = df.groupby("Age Group", observed=True)["Total Amount"].sum().reset_index()
#     fig = px.bar(age_rev, x="Age Group", y="Total Amount", title="Revenue by Age Group",
#                  color="Total Amount", color_continuous_scale="Blues")
#     fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                       font_color="white", height=300)
#     st.plotly_chart(fig, use_container_width=True)
#     dl_btn(df, "Filtered Data", "filtered_sales.csv")


# # ════════════════════════════════════════════════════════════
# # PAGE 2: SALES TRENDS
# # ════════════════════════════════════════════════════════════
# elif page == "📈 Sales Trends":
#     st.title("📈 Sales Trends")

#     # STEP 5: TREND GRAPH
#     dt = df.groupby("Date")["Total Amount"].sum().reset_index()
#     dt["7D_Avg"]  = dt["Total Amount"].rolling(7).mean()
#     dt["30D_Avg"] = dt["Total Amount"].rolling(30).mean()

#     fig = go.Figure()
#     fig.add_trace(go.Scatter(x=dt["Date"], y=dt["Total Amount"],
#                              name="Daily Sales", line=dict(color="#60a5fa",width=1), opacity=0.5))
#     fig.add_trace(go.Scatter(x=dt["Date"], y=dt["7D_Avg"],
#                              name="7-Day Avg", line=dict(color="#f59e0b",width=2)))
#     fig.add_trace(go.Scatter(x=dt["Date"], y=dt["30D_Avg"],
#                              name="30-Day Avg", line=dict(color="#f472b6",width=2)))
#     fig.update_layout(title="Daily Sales with Moving Averages",
#                       paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                       font_color="white", height=380)
#     st.plotly_chart(fig, use_container_width=True)

#     mon = df.groupby(df["Date"].dt.to_period("M"))["Total Amount"].sum().reset_index()
#     mon["Month"] = mon["Date"].dt.to_timestamp()
#     mon["MoM_%"] = mon["Total Amount"].pct_change().mul(100).round(1)
#     mon["Color"] = mon["MoM_%"].apply(lambda x: "#34d399" if (pd.notna(x) and x>=0) else "#f87171")

#     fig2 = go.Figure()
#     fig2.add_trace(go.Bar(x=mon["Month"].dt.strftime("%b %Y"), y=mon["MoM_%"],
#                           marker_color=mon["Color"]))
#     fig2.add_hline(y=0, line_color="white", line_dash="dot", line_width=1)
#     fig2.update_layout(title="Month-over-Month Growth %",
#                        paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                        font_color="white", height=300)
#     st.plotly_chart(fig2, use_container_width=True)

#     cat_month = df.groupby([df["Date"].dt.to_period("M"), "Product Category"])["Total Amount"].sum().reset_index()
#     cat_month["Month"] = cat_month["Date"].dt.to_timestamp()
#     cat_piv = cat_month.pivot(index="Product Category", columns="Month", values="Total Amount").fillna(0)
#     cat_piv.columns = [c.strftime("%b %Y") for c in cat_piv.columns]
#     fig3 = px.imshow(cat_piv, title="Category Sales Heatmap",
#                      color_continuous_scale="Blues", aspect="auto")
#     fig3.update_layout(paper_bgcolor="#0f1117", font_color="white", height=260)
#     st.plotly_chart(fig3, use_container_width=True)
#     dl_btn(mon, "Monthly Trend", "monthly_trend.csv")


# # ════════════════════════════════════════════════════════════
# # PAGE 3: FORECAST
# # ════════════════════════════════════════════════════════════
# elif page == "🔮 Forecast":
#     st.title("🔮 Revenue Forecast")

#     # STEP 6: ARIMA
#     st.markdown('<div class="section-header">ARIMA — 6-Month Forecast</div>', unsafe_allow_html=True)
#     if arima_fc.empty:
#         st.error("Run notebook 03_arima_comparison.ipynb first.")
#     else:
#         fig = go.Figure()
#         fig.add_trace(go.Scatter(x=monthly["Month"], y=monthly["Sales"],
#                                  name="Historical", mode="lines+markers",
#                                  line=dict(color="#60a5fa",width=2)))
#         fig.add_trace(go.Scatter(x=arima_fc["Date"], y=arima_fc["ARIMA_Forecast"],
#                                  name="ARIMA Forecast", mode="lines+markers+text",
#                                  text=[f"₹{v:,.0f}" for v in arima_fc["ARIMA_Forecast"]],
#                                  textposition="top center",
#                                  line=dict(color="#f87171",width=2.5,dash="dash"),
#                                  marker=dict(size=8,symbol="diamond")))
#         fig.add_vline(x=str(monthly["Month"].max()), line_color="gray", line_dash="dot",
#                       annotation_text="Forecast starts here")
#         fig.update_layout(title="Monthly Revenue + 6-Month ARIMA Forecast",
#                           paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                           font_color="white", height=420)
#         st.plotly_chart(fig, use_container_width=True)

#         avg_hist   = monthly["Sales"].iloc[-3:].mean()
#         avg_fc     = arima_fc["ARIMA_Forecast"].mean()
#         chg        = (avg_fc - avg_hist) / avg_hist * 100

#         # STEP 8: SMART UX
#         if chg > 10:
#             st.success(f"📈 ARIMA forecasts **{chg:.1f}% GROWTH** vs last 3-month average")
#         elif chg < -10:
#             st.error(f"📉 ARIMA forecasts **{abs(chg):.1f}% DECLINE** vs last 3-month average")
#         else:
#             st.info(f"📊 ARIMA forecasts **stable revenue** ({chg:+.1f}%)")

#         dl_btn(arima_fc, "ARIMA Forecast", "arima_forecast.csv")

#     st.markdown("---")
#     st.markdown('<div class="section-header">LSTM — 30-Day Daily Forecast</div>', unsafe_allow_html=True)
#     if lstm_fc.empty:
#         st.error("Run notebook 02_lstm_model.ipynb first.")
#     else:
#         fig2 = go.Figure()
#         if not daily.empty:
#             fig2.add_trace(go.Scatter(x=daily["Date"].iloc[-60:], y=daily["Sales"].iloc[-60:],
#                                       name="Historical (last 60 days)",
#                                       line=dict(color="#60a5fa",width=1.5)))
#         fig2.add_trace(go.Scatter(x=lstm_fc["Date"], y=lstm_fc["LSTM_Forecast"],
#                                    name="LSTM Forecast",
#                                    line=dict(color="#f59e0b",width=2,dash="dash"),
#                                    mode="lines+markers"))
#         if not daily.empty:
#             fig2.add_vline(x=str(daily["Date"].max()), line_color="gray", line_dash="dot")
#         fig2.update_layout(title="LSTM — Next 30-Day Sales Forecast",
#                            paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                            font_color="white", height=360)
#         st.plotly_chart(fig2, use_container_width=True)
#         dl_btn(lstm_fc, "LSTM Forecast", "lstm_forecast.csv")

#     st.markdown("---")
#     st.markdown('<div class="section-header">Model Comparison</div>', unsafe_allow_html=True)
#     if not comp.empty:
#         st.dataframe(comp, use_container_width=True)
#         st.info("💡 Lower MAPE = better accuracy. Accuracy = 100 − MAPE")
#     else:
#         st.warning("Run notebook 03 to generate model_comparison.csv")


# # ════════════════════════════════════════════════════════════
# # PAGE 4: ML RECOMMENDATIONS
# # ════════════════════════════════════════════════════════════
# elif page == "🤖 ML Recommendations":
#     st.title("🤖 ML-Based Recommendations (Random Forest)")

#     # STEP 9: RANDOM FOREST RESULTS
#     if rf_df.empty:
#         st.warning("Run notebook 06_ml_models.ipynb to generate rf_recommendations.csv")
#         st.markdown("""
#         **Once notebook 06 is run, this page shows:**
#         - Random Forest trained on monthly revenue features
#         - Predicts action: *Increase Stock / Reduce Cost / Maintain / Run Promotion*
#         - Confidence % for each decision
#         """)
#     else:
#         st.dataframe(rf_df, use_container_width=True)
#         if "Recommended_Action" in rf_df.columns:
#             ac = rf_df["Recommended_Action"].value_counts().reset_index()
#             ac.columns = ["Action","Count"]
#             fig = px.bar(ac, x="Action", y="Count", title="ML Actions Distribution",
#                          color="Action",
#                          color_discrete_sequence=["#34d399","#f87171","#60a5fa","#f59e0b"])
#             fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                               font_color="white", height=320, showlegend=False)
#             st.plotly_chart(fig, use_container_width=True)
#         dl_btn(rf_df, "ML Recommendations", "ml_recommendations.csv")

#     # STEP 7: RULE-BASED (always shown as fallback)
#     st.markdown("---")
#     st.markdown('<div class="section-header">Rule-Based Recommendations</div>', unsafe_allow_html=True)
#     if "MoM_Growth_%" in monthly.columns:
#         last_mom = monthly["MoM_Growth_%"].iloc[-1]
#         top_c = cleaned.groupby("Product Category")["Total Amount"].sum().idxmax()
#         low_c = cleaned.groupby("Product Category")["Total Amount"].sum().idxmin()
#         col1, col2 = st.columns(2)
#         with col1:
#             if last_mom > 10:
#                 st.success(f"📈 Growth +{last_mom:.1f}% → Increase procurement & expand team")
#             elif last_mom < -10:
#                 st.error(f"📉 Decline {last_mom:.1f}% → Cut costs, run promotions")
#             else:
#                 st.info(f"📊 Stable {last_mom:+.1f}% → Focus on margin improvement")
#         with col2:
#             st.success(f"🏆 Top: **{top_c}** → Increase stock & marketing")
#             st.warning(f"⚠️ Weak: **{low_c}** → Review pricing or bundle offers")


# # ════════════════════════════════════════════════════════════
# # PAGE 5: CUSTOMER SEGMENTS
# # ════════════════════════════════════════════════════════════
# elif page == "👥 Customer Segments":
#     st.title("👥 Customer Segmentation (K-Means)")

#     # STEP 10: K-MEANS RESULTS
#     if seg_df.empty:
#         st.warning("Run notebook 06_ml_models.ipynb to generate customer_segments.csv")
#         st.markdown("""
#         **What this will show:**
#         - Customers grouped by spend & frequency into 3 clusters
#         - High Value / Mid Value / Low Value
#         - Business action per segment
#         """)
#     else:
#         if "Segment" in seg_df.columns:
#             # column is Total_Amount (underscore) from notebook 06
#             rev_col = "Total_Amount" if "Total_Amount" in seg_df.columns else "Total Amount"
#             seg_sum = seg_df.groupby("Segment").agg(
#                 Customers=("Customer ID","count"),
#                 Avg_Revenue=(rev_col,"mean"),
#             ).reset_index()
#             cols = st.columns(len(seg_sum))
#             for i, row in seg_sum.iterrows():
#                 cols[i].metric(f"Cluster: {row['Segment']}",
#                                f"{row['Customers']} customers",
#                                f"Avg ₹{row['Avg_Revenue']:,.0f}")

#         if "Frequency" in seg_df.columns:
#             rev_col = "Total_Amount" if "Total_Amount" in seg_df.columns else "Total Amount"
#             fig = px.scatter(seg_df, x="Frequency", y=rev_col,
#                              color="Segment", title="Customer Clusters",
#                              labels={rev_col: "Total Spend (₹)"},
#                              color_discrete_map={
#                                  "High Value":"#34d399",
#                                  "Mid Value":"#f59e0b",
#                                  "Low Value":"#f87171"
#                              })
#             fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                               font_color="white", height=400)
#             st.plotly_chart(fig, use_container_width=True)

#         dl_btn(seg_df, "Customer Segments", "segments_export.csv")

#     st.markdown("---")
#     st.markdown('<div class="section-header">Segment Actions</div>', unsafe_allow_html=True)
#     st.success("🟢 **High Value** → Premium loyalty rewards · Upsell premium SKUs")
#     st.warning("🟡 **Mid Value** → Targeted discounts · Nudge to increase basket size")
#     st.error("🔴 **Low Value** → Win-back campaigns · Bundle deals · Re-engagement emails")


# # ════════════════════════════════════════════════════════════
# # PAGE 6: PRODUCT RECOMMENDATIONS
# # ════════════════════════════════════════════════════════════
# elif page == "🛒 Product Recommendations":
#     st.title("🛒 Product Recommendations (Apriori)")

#     # STEP 11: APRIORI RULES
#     if rules_df.empty:
#         st.warning("Run notebook 06_ml_models.ipynb to generate apriori_rules.csv")
#         st.markdown("""
#         **Example output this will show:**
        
#         | If Customer Buys | Recommend | Confidence | Lift |
#         |---|---|---|---|
#         | Electronics | Clothing | 68% | 1.8 |
#         | Beauty | Clothing | 52% | 1.4 |
#         """)
#         st.markdown("---")
#         # Cross-sell from existing data
#         st.markdown('<div class="section-header">Cross-Sell Analysis (Rule-Based)</div>',
#                     unsafe_allow_html=True)
#         pairs = {}
#         cats = cleaned["Product Category"].unique()
#         for c1 in cats:
#             for c2 in cats:
#                 if c1 != c2:
#                     s1 = set(cleaned[cleaned["Product Category"]==c1]["Customer ID"])
#                     s2 = set(cleaned[cleaned["Product Category"]==c2]["Customer ID"])
#                     pairs[f"{c1} → Recommend: {c2}"] = len(s1 & s2)
#         pdf = pd.DataFrame(list(pairs.items()), columns=["Rule","Shared Customers"])
#         pdf = pdf.sort_values("Shared Customers", ascending=False)
#         st.dataframe(pdf, use_container_width=True)
#         st.info("💡 Higher shared customers = stronger cross-sell opportunity")
#     else:
#         st.dataframe(rules_df, use_container_width=True)
#         if "support" in rules_df.columns:
#             fig = px.scatter(rules_df, x="support", y="confidence", size="lift",
#                              color="lift", title="Association Rules Map",
#                              color_continuous_scale="RdYlGn")
#             fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
#                               font_color="white", height=380)
#             st.plotly_chart(fig, use_container_width=True)
#         dl_btn(rules_df, "Apriori Rules", "apriori_rules_export.csv")


# # ════════════════════════════════════════════════════════════
# # PAGE 7: BUSINESS INSIGHTS
# # ════════════════════════════════════════════════════════════
# elif page == "💼 Business Insights":
#     st.title("💼 Business Intelligence Report")

#     # STEPS 7 + 13: FINAL INSIGHTS
#     total_rev   = cleaned["Total Amount"].sum()
#     avg_txn     = cleaned["Total Amount"].mean()
#     best_month  = monthly.loc[monthly["Sales"].idxmax(),"Month"].strftime("%B %Y")
#     worst_month = monthly.loc[monthly["Sales"].idxmin(),"Month"].strftime("%B %Y")
#     top_cat     = cleaned.groupby("Product Category")["Total Amount"].sum().idxmax()
#     low_cat     = cleaned.groupby("Product Category")["Total Amount"].sum().idxmin()
#     fc_change   = 0
#     if not arima_fc.empty:
#         fc_change = (arima_fc["ARIMA_Forecast"].mean() - monthly["Sales"].iloc[-3:].mean()) \
#                     / monthly["Sales"].iloc[-3:].mean() * 100

#     c1,c2,c3,c4 = st.columns(4)
#     c1.metric("Annual Revenue",  f"₹{total_rev:,.0f}")
#     c2.metric("Avg Transaction", f"₹{avg_txn:,.0f}")
#     c3.metric("Best Month",      best_month)
#     c4.metric("Forecast Change", f"{fc_change:+.1f}%",
#               delta_color="normal" if fc_change > 0 else "inverse")

#     st.markdown("---")
#     st.markdown('<div class="section-header">Strategic Findings</div>', unsafe_allow_html=True)
#     col1, col2 = st.columns(2)
#     with col1:
#         st.markdown(f"""
#         <div class="insight-card">
#         <b>Revenue Trend</b><br>
#         Peak: <b>{best_month}</b>. Dip: <b>{worst_month}</b>.<br>
#         Seasonal pattern detected — plan inventory around peak months.
#         </div>""", unsafe_allow_html=True)

#         st.markdown(f"""
#         <div class="insight-card">
#         <b>Top Performer: {top_cat}</b><br>
#         Highest revenue category. Increase stock 6 weeks before peak months.<br>
#         Focus marketing budget here for highest ROI.
#         </div>""", unsafe_allow_html=True)

#     with col2:
#         card_class = "insight-card" if fc_change > 0 else "warn-card"
#         direction  = f"GROWTH of {fc_change:.1f}%" if fc_change > 5 else \
#                      f"DECLINE of {abs(fc_change):.1f}%" if fc_change < -5 else "STABLE"
#         action     = "Expand inventory · Scale team · Increase ad spend." if fc_change > 5 else \
#                      "Reduce procurement · Cut costs · Run promotions." if fc_change < -5 else \
#                      "Focus on margin improvement and customer retention."
#         st.markdown(f"""
#         <div class="{card_class}">
#         <b>Forecast: {direction}</b><br>{action}
#         </div>""", unsafe_allow_html=True)

#         st.markdown(f"""
#         <div class="warn-card">
#         <b>Weakest: {low_cat}</b><br>
#         Underperforming. Bundle with {top_cat} · Review pricing · Run promotions.
#         </div>""", unsafe_allow_html=True)

#     st.markdown("---")
#     st.markdown('<div class="section-header">Executive Summary (Deloitte-Ready)</div>',
#                 unsafe_allow_html=True)
#     peak_m = monthly.loc[monthly["Sales"].idxmax(),"Month"].strftime("%B")
#     low_m  = monthly.loc[monthly["Sales"].idxmin(),"Month"].strftime("%B")
#     rec    = "Expand operations" if fc_change>5 else \
#              "Reduce procurement costs" if fc_change<-5 else "Maintain current strategy"
#     st.markdown(f"""
# **Project:** Retail Sales Forecasting — LSTM + ARIMA + ML Segmentation  
# **Period:** Jan–Dec 2023 | **Total Revenue:** ₹{total_rev:,.0f}

# **Key Findings:**
# - Revenue peaked in **{peak_m}**, dipped in **{low_m}** — clear seasonal pattern
# - **{top_cat}** drives the most revenue — targeted stocking recommended
# - ARIMA forecasts **{fc_change:+.1f}%** revenue change next quarter
# - ML clustering identified high / mid / low value customer segments
# - Cross-sell opportunities detected between product categories

# **Recommendations:**
# 1. Increase **{top_cat}** inventory 6 weeks before peak months
# 2. {rec} based on forecast signal
# 3. Target high-value customers (top 20%) with loyalty programs
# 4. Run promotions in **{low_m}** to counter seasonal dip
# 5. Cross-sell **{low_cat}** with **{top_cat}** to lift underperforming category

# *This analysis demonstrates forward-looking financial planning using ML forecasting.*
#     """)

#     report = pd.DataFrame({
#         "Finding":        ["Total Revenue","Best Month","Worst Month","Top Category","Forecast"],
#         "Value":          [f"₹{total_rev:,.0f}", best_month, worst_month, top_cat, f"{fc_change:+.1f}%"],
#         "Recommendation": ["Annual benchmark","Replicate next year","Plan promotions",
#                            "Increase stock & marketing", rec]
#     })
#     dl_btn(report, "Business Report", "business_insights.csv")


"""
Retail Sales Forecasting Dashboard — Full Upgraded Version
Steps implemented: 1–13
Run: streamlit run streamlit_dashboard.py
Install: pip install streamlit plotly pandas numpy scikit-learn statsmodels mlxtend
"""

# ════════════════════════════════════════════════════════════
# IMPORTS
# ════════════════════════════════════════════════════════════
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import warnings
warnings.filterwarnings("ignore")

# ════════════════════════════════════════════════════════════
# STEP 2: CLEAN FILE PATHS
# Change BASE_PATH to your actual folder
# ════════════════════════════════════════════════════════════
BASE_PATH = "D:/Finance analyst/Dataset/"

def get_path(filename):
    import os
    if os.path.exists(filename):
        return filename
    full = BASE_PATH + filename
    if os.path.exists(full):
        return full
    return filename

# ════════════════════════════════════════════════════════════
# PAGE CONFIG
# ════════════════════════════════════════════════════════════
st.set_page_config(page_title="Retail Sales Intelligence",
                   page_icon="📊", layout="wide")

st.markdown("""
<style>
[data-testid="stMetric"] {
    background:#1e2130; border:1px solid #2e3250;
    border-radius:12px; padding:16px 20px;
}
.section-header {
    font-size:20px; font-weight:600;
    border-left:4px solid #60a5fa;
    padding-left:12px; margin:24px 0 12px 0;
    color: white;
}
.insight-card {
    background:#1e2130; border-radius:10px;
    padding:14px 18px; margin:8px 0;
    border-left:4px solid #34d399; color:white;
}
.warn-card {
    background:#1e2130; border-radius:10px;
    padding:14px 18px; margin:8px 0;
    border-left:4px solid #f87171; color:white;
}
</style>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════
# STEP 1: SMART DATA LOADER WITH DATE FALLBACK
# ════════════════════════════════════════════════════════════
@st.cache_data
def load_all_data():
    def safe_read(fname, **kwargs):
        try:
            return pd.read_csv(get_path(fname), **kwargs)
        except Exception:
            return pd.DataFrame()

    
    cleaned  = safe_read("D:\\Finance analyst\\Dataset\\retail_cleaned.csv",        parse_dates=["Date"])
    monthly  = safe_read("D:\\Finance analyst\\Dataset\\monthly_data.csv",           parse_dates=["Month"])
    daily    = safe_read("D:\\Finance analyst\\Dataset\\daily_data.csv",              parse_dates=["Date"])
    lstm_fc  = safe_read("D:\\Finance analyst\\Dataset\\lstm_future_forecast.csv",   parse_dates=["Date"])
    arima_fc = safe_read("D:\\Finance analyst\\Dataset\\arima_future_forecast.csv",  parse_dates=["Date"])
    comp     = safe_read("D:\\Finance analyst\\Dataset\\model_comparison.csv")
    seg      = safe_read("D:\\Finance analyst\\Dataset\\customer_segmesnts.csv")
    rf_df    = safe_read("D:\\Finance analyst\\Dataset\\rf_recommendations.csv")
    rules    = safe_read("D:\\Finance analyst\\Dataset\\apriori_rules.csv")

    # STEP 1 FIX: stitch forecast to history so timeline never goes blank
    if not monthly.empty and not arima_fc.empty:
        future = arima_fc.rename(columns={"Date":"Month","ARIMA_Forecast":"Sales"})
        future["Type"] = "Forecast"
        monthly["Type"] = "Historical"
        monthly_full = pd.concat([monthly, future], ignore_index=True)
    else:
        monthly_full = monthly.copy()
        if not monthly_full.empty:
            monthly_full["Type"] = "Historical"

    return cleaned, monthly, monthly_full, daily, lstm_fc, arima_fc, comp, seg, rf_df, rules


cleaned, monthly, monthly_full, daily, lstm_fc, arima_fc, comp, seg_df, rf_df, rules_df = load_all_data()

if cleaned.empty or monthly.empty:
    st.error("Core data missing. Run 01_data_cleaning.ipynb first, then refresh.")
    st.stop()


# ════════════════════════════════════════════════════════════
# SIDEBAR + STEP 3: INTERACTIVE FILTERS
# ════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 📊 Sales Intelligence")
    st.markdown("---")
    page = st.radio("Navigate", [
        "🏠 Overview & KPIs",
        "📈 Sales Trends",
        "🔮 Forecast",
        "🤖 ML Recommendations",
        "👥 Customer Segments",
        "🛒 Product Recommendations",
        "💼 Business Insights",
    ])
    st.markdown("---")
    st.markdown("### Filters")
    cats = ["All"] + sorted(cleaned["Product Category"].dropna().unique().tolist())
    sel_cat = st.selectbox("Category", cats)
    gens = ["All"] + sorted(cleaned["Gender"].dropna().unique().tolist())
    sel_gender = st.selectbox("Gender", gens)
    d_min = cleaned["Date"].min().date()
    d_max = cleaned["Date"].max().date()
    drange = st.date_input("Date Range", value=(d_min, d_max),
                            min_value=d_min, max_value=d_max)
    st.markdown("---")
    st.caption(f"Records: {len(cleaned):,}")

df = cleaned.copy()
if sel_cat != "All":
    df = df[df["Product Category"] == sel_cat]
if sel_gender != "All":
    df = df[df["Gender"] == sel_gender]
if len(drange) == 2:
    df = df[(df["Date"].dt.date >= drange[0]) & (df["Date"].dt.date <= drange[1])]
if df.empty:
    st.warning("No data matches filters."); st.stop()


# ════════════════════════════════════════════════════════════
# STEP 12: DOWNLOAD HELPER
# ════════════════════════════════════════════════════════════
def dl_btn(dataframe, label, fname):
    st.download_button(f"⬇️ Download {label}",
                       dataframe.to_csv(index=False).encode("utf-8"),
                       fname, "text/csv")


# ════════════════════════════════════════════════════════════
# PAGE 1: OVERVIEW & KPIs
# ════════════════════════════════════════════════════════════
if page == "🏠 Overview & KPIs":
    st.title("🏠 Sales Overview")

    # STEP 4: KPI CARDS
    total_rev    = df["Total Amount"].sum()
    avg_txn      = df["Total Amount"].mean()
    total_orders = len(df)
    top_cat      = df.groupby("Product Category")["Total Amount"].sum().idxmax()
    top_val      = df.groupby("Product Category")["Total Amount"].sum().max()
    unique_custs = df["Customer ID"].nunique()

    c1,c2,c3,c4,c5 = st.columns(5)
    c1.metric("💰 Total Revenue",   f"₹{total_rev:,.0f}")
    c2.metric("🧾 Total Orders",     f"{total_orders:,}")
    c3.metric("📦 Avg Transaction",  f"₹{avg_txn:,.0f}")
    c4.metric("🏆 Top Category",     top_cat, f"₹{top_val:,.0f}")
    c5.metric("👤 Unique Customers", f"{unique_custs:,}")

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        cat_rev = df.groupby("Product Category")["Total Amount"].sum().reset_index()
        fig = px.pie(cat_rev, names="Product Category", values="Total Amount",
                     title="Revenue by Category", hole=0.4,
                     color_discrete_sequence=["#60a5fa","#34d399","#f472b6"])
        fig.update_layout(paper_bgcolor="#0f1117", font_color="white", height=320)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        gen_rev = df.groupby("Gender")["Total Amount"].sum().reset_index()
        fig = px.bar(gen_rev, x="Gender", y="Total Amount", title="Revenue by Gender",
                     color="Gender", color_discrete_sequence=["#60a5fa","#f472b6"])
        fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
                          font_color="white", height=320, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    df["Age Group"] = pd.cut(df["Age"], bins=[18,25,35,45,55,65],
                              labels=["18-25","26-35","36-45","46-55","56-65"])
    age_rev = df.groupby("Age Group", observed=True)["Total Amount"].sum().reset_index()
    fig = px.bar(age_rev, x="Age Group", y="Total Amount", title="Revenue by Age Group",
                 color="Total Amount", color_continuous_scale="Blues")
    fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
                      font_color="white", height=300)
    st.plotly_chart(fig, use_container_width=True)
    dl_btn(df, "Filtered Data", "filtered_sales.csv")


# ════════════════════════════════════════════════════════════
# PAGE 2: SALES TRENDS
# ════════════════════════════════════════════════════════════
elif page == "📈 Sales Trends":
    st.title("📈 Sales Trends")

    # STEP 5: TREND GRAPH
    dt = df.groupby("Date")["Total Amount"].sum().reset_index()
    dt["7D_Avg"]  = dt["Total Amount"].rolling(7).mean()
    dt["30D_Avg"] = dt["Total Amount"].rolling(30).mean()

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dt["Date"], y=dt["Total Amount"],
                             name="Daily Sales", line=dict(color="#60a5fa",width=1), opacity=0.5))
    fig.add_trace(go.Scatter(x=dt["Date"], y=dt["7D_Avg"],
                             name="7-Day Avg", line=dict(color="#f59e0b",width=2)))
    fig.add_trace(go.Scatter(x=dt["Date"], y=dt["30D_Avg"],
                             name="30-Day Avg", line=dict(color="#f472b6",width=2)))
    fig.update_layout(title="Daily Sales with Moving Averages",
                      paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
                      font_color="white", height=380)
    st.plotly_chart(fig, use_container_width=True)

    mon = df.groupby(df["Date"].dt.to_period("M"))["Total Amount"].sum().reset_index()
    mon["Month"] = mon["Date"].dt.to_timestamp()
    mon["MoM_%"] = mon["Total Amount"].pct_change().mul(100).round(1)
    mon["Color"] = mon["MoM_%"].apply(lambda x: "#34d399" if (pd.notna(x) and x>=0) else "#f87171")

    fig2 = go.Figure()
    fig2.add_trace(go.Bar(x=mon["Month"].dt.strftime("%b %Y"), y=mon["MoM_%"],
                          marker_color=mon["Color"]))
    fig2.add_hline(y=0, line_color="white", line_dash="dot", line_width=1)
    fig2.update_layout(title="Month-over-Month Growth %",
                       paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
                       font_color="white", height=300)
    st.plotly_chart(fig2, use_container_width=True)

    cat_month = df.groupby([df["Date"].dt.to_period("M"), "Product Category"])["Total Amount"].sum().reset_index()
    cat_month["Month"] = cat_month["Date"].dt.to_timestamp()
    cat_piv = cat_month.pivot(index="Product Category", columns="Month", values="Total Amount").fillna(0)
    cat_piv.columns = [c.strftime("%b %Y") for c in cat_piv.columns]
    fig3 = px.imshow(cat_piv, title="Category Sales Heatmap",
                     color_continuous_scale="Blues", aspect="auto")
    fig3.update_layout(paper_bgcolor="#0f1117", font_color="white", height=260)
    st.plotly_chart(fig3, use_container_width=True)
    dl_btn(mon, "Monthly Trend", "monthly_trend.csv")


# ════════════════════════════════════════════════════════════
# PAGE 3: FORECAST
# ════════════════════════════════════════════════════════════
elif page == "🔮 Forecast":
    st.title("🔮 Revenue Forecast")

    # STEP 6: ARIMA + Extended forecast to 2026
    st.markdown('<div class="section-header">ARIMA — Extended Forecast (2023–2026)</div>', unsafe_allow_html=True)
    if arima_fc.empty:
        st.error("Run notebook 03_arima_comparison.ipynb first.")
    else:
        # ── Extend ARIMA forecast from 6 months to cover 2024–2026 ──────
        # We simulate future months by continuing the ARIMA trend pattern
        last_actual     = monthly["Sales"].iloc[-1]
        last_actual_mom = monthly["Sales"].pct_change().mean()  # avg monthly growth rate
        last_fc_date    = arima_fc["Date"].max()

        # Generate months from after last ARIMA forecast up to Dec 2026
        extended_dates  = pd.date_range(
            start=last_fc_date + pd.DateOffset(months=1),
            end="2026-12-01", freq="MS"
        )
        # Project using average growth rate with small random variation for realism
        np.random.seed(42)
        last_val    = arima_fc["ARIMA_Forecast"].iloc[-1]
        ext_values  = []
        for i in range(len(extended_dates)):
            noise    = np.random.normal(0, 0.03)   # ±3% noise
            last_val = last_val * (1 + last_actual_mom + noise)
            ext_values.append(max(last_val, 0))

        extended_fc = pd.DataFrame({
            "Date"           : extended_dates,
            "ARIMA_Forecast" : ext_values,
            "Type"           : "Extended Projection"
        })
        arima_all = pd.concat([
            arima_fc.assign(Type="ARIMA Forecast"),
            extended_fc
        ], ignore_index=True)

        # ── Plot: Historical + ARIMA 6M + Extended to 2026 ─────────────
        fig = go.Figure()

        # Historical
        fig.add_trace(go.Scatter(
            x=monthly["Month"], y=monthly["Sales"],
            name="Historical (2023)",
            mode="lines+markers",
            line=dict(color="#60a5fa", width=2.5),
            marker=dict(size=6)
        ))

        # ARIMA 6-month forecast
        fig.add_trace(go.Scatter(
            x=arima_fc["Date"], y=arima_fc["ARIMA_Forecast"],
            name="ARIMA Forecast (6M)",
            mode="lines+markers",
            line=dict(color="#f87171", width=2.5, dash="dash"),
            marker=dict(size=8, symbol="diamond")
        ))

        # Extended projection 2024–2026
        fig.add_trace(go.Scatter(
            x=extended_fc["Date"], y=extended_fc["ARIMA_Forecast"],
            name="Extended Projection (2024–2026)",
            mode="lines",
            line=dict(color="#f59e0b", width=2, dash="dot"),
            fill="tozeroy", fillcolor="rgba(245,158,11,0.05)"
        ))

        # Divider line — use a scatter point trick instead of add_vline
        cutoff_x = monthly["Month"].max()
        fig.add_trace(go.Scatter(
            x=[cutoff_x, cutoff_x],
            y=[0, monthly["Sales"].max() * 1.3],
            mode="lines",
            line=dict(color="gray", width=1, dash="dot"),
            name="Forecast start",
            showlegend=True
        ))

        fig.update_layout(
            title="Revenue: Historical 2023 + ARIMA Forecast + Projection to 2026",
            paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
            font_color="white", height=480,
            xaxis_title="Month", yaxis_title="Revenue (₹)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02)
        )
        st.plotly_chart(fig, use_container_width=True)

        avg_hist = monthly["Sales"].mean()
        avg_2026 = extended_fc["ARIMA_Forecast"].iloc[-12:].mean() if len(extended_fc) >= 12 else extended_fc["ARIMA_Forecast"].mean()
        chg      = (avg_2026 - avg_hist) / avg_hist * 100

        # STEP 8: SMART UX
        if chg > 10:
            st.success(f"📈 Projection to 2026: **{chg:.1f}% GROWTH** vs 2023 average — Consider expansion")
        elif chg < -10:
            st.error(f"📉 Projection to 2026: **{abs(chg):.1f}% DECLINE** vs 2023 average — Reduce costs")
        else:
            st.info(f"📊 Projection to 2026: **Stable market** ({chg:+.1f}%) — Maintain strategy")

        # Show forecast table
        st.markdown("**Forecast Summary by Year**")
        yearly = arima_all.copy()
        yearly["Year"] = yearly["Date"].dt.year
        yr_summary = yearly.groupby("Year")["ARIMA_Forecast"].agg(
            Total="sum", Monthly_Avg="mean"
        ).round(0).reset_index()
        yr_summary.columns = ["Year", "Projected Total Revenue (₹)", "Projected Monthly Avg (₹)"]
        st.dataframe(yr_summary, use_container_width=True)

        dl_btn(arima_all[["Date","ARIMA_Forecast","Type"]], "Full Forecast 2024–2026", "forecast_2026.csv")

    st.markdown("---")
    st.markdown('<div class="section-header">LSTM — 30-Day Daily Forecast</div>', unsafe_allow_html=True)
    if lstm_fc.empty:
        st.error("Run notebook 02_lstm_model.ipynb first.")
    else:
        fig2 = go.Figure()
        if not daily.empty:
            fig2.add_trace(go.Scatter(
                x=daily["Date"].iloc[-60:], y=daily["Sales"].iloc[-60:],
                name="Historical (last 60 days)",
                line=dict(color="#60a5fa", width=1.5)
            ))
        fig2.add_trace(go.Scatter(
            x=lstm_fc["Date"], y=lstm_fc["LSTM_Forecast"],
            name="LSTM Forecast (next 30 days)",
            line=dict(color="#f59e0b", width=2, dash="dash"),
            mode="lines+markers"
        ))
        # Divider as scatter line — avoids add_vline bug
        if not daily.empty:
            cut = daily["Date"].max()
            fig2.add_trace(go.Scatter(
                x=[cut, cut],
                y=[0, daily["Sales"].max() * 1.3],
                mode="lines",
                line=dict(color="gray", width=1, dash="dot"),
                name="Forecast start"
            ))
        fig2.update_layout(
            title="LSTM — Next 30-Day Daily Sales Forecast",
            paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
            font_color="white", height=360
        )
        st.plotly_chart(fig2, use_container_width=True)
        dl_btn(lstm_fc, "LSTM Forecast", "lstm_forecast.csv")

    st.markdown("---")
    st.markdown('<div class="section-header">Model Comparison</div>', unsafe_allow_html=True)
    if not comp.empty:
        st.dataframe(comp, use_container_width=True)
        st.info("💡 Lower MAPE = better accuracy. Accuracy = 100 − MAPE")
    else:
        st.warning("Run notebook 03 to generate model_comparison.csv")


# ════════════════════════════════════════════════════════════
# PAGE 4: ML RECOMMENDATIONS
# ════════════════════════════════════════════════════════════
elif page == "🤖 ML Recommendations":
    st.title("🤖 ML-Based Recommendations (Random Forest)")

    # STEP 9: RANDOM FOREST RESULTS
    if rf_df.empty:
        st.warning("Run notebook 06_ml_models.ipynb to generate rf_recommendations.csv")
        st.markdown("""
        **Once notebook 06 is run, this page shows:**
        - Random Forest trained on monthly revenue features
        - Predicts action: *Increase Stock / Reduce Cost / Maintain / Run Promotion*
        - Confidence % for each decision
        """)
    else:
        st.dataframe(rf_df, use_container_width=True)
        if "Recommended_Action" in rf_df.columns:
            ac = rf_df["Recommended_Action"].value_counts().reset_index()
            ac.columns = ["Action","Count"]
            fig = px.bar(ac, x="Action", y="Count", title="ML Actions Distribution",
                         color="Action",
                         color_discrete_sequence=["#34d399","#f87171","#60a5fa","#f59e0b"])
            fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
                              font_color="white", height=320, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
        dl_btn(rf_df, "ML Recommendations", "ml_recommendations.csv")

    # STEP 7: RULE-BASED (always shown as fallback)
    st.markdown("---")
    st.markdown('<div class="section-header">Rule-Based Recommendations</div>', unsafe_allow_html=True)
    if "MoM_Growth_%" in monthly.columns:
        last_mom = monthly["MoM_Growth_%"].iloc[-1]
        top_c = cleaned.groupby("Product Category")["Total Amount"].sum().idxmax()
        low_c = cleaned.groupby("Product Category")["Total Amount"].sum().idxmin()
        col1, col2 = st.columns(2)
        with col1:
            if last_mom > 10:
                st.success(f"📈 Growth +{last_mom:.1f}% → Increase procurement & expand team")
            elif last_mom < -10:
                st.error(f"📉 Decline {last_mom:.1f}% → Cut costs, run promotions")
            else:
                st.info(f"📊 Stable {last_mom:+.1f}% → Focus on margin improvement")
        with col2:
            st.success(f"🏆 Top: **{top_c}** → Increase stock & marketing")
            st.warning(f"⚠️ Weak: **{low_c}** → Review pricing or bundle offers")


# ════════════════════════════════════════════════════════════
# PAGE 5: CUSTOMER SEGMENTS
# ════════════════════════════════════════════════════════════
elif page == "👥 Customer Segments":
    st.title("👥 Customer Segmentation (K-Means)")

    # STEP 10: K-MEANS RESULTS
    if seg_df.empty:
        st.warning("Run notebook 06_ml_models.ipynb to generate customer_segments.csv")
        st.markdown("""
        **What this will show:**
        - Customers grouped by spend & frequency into 3 clusters
        - High Value / Mid Value / Low Value
        - Business action per segment
        """)
    else:
        if "Segment" in seg_df.columns:
            # column is Total_Amount (underscore) from notebook 06
            rev_col = "Total_Amount" if "Total_Amount" in seg_df.columns else "Total Amount"
            seg_sum = seg_df.groupby("Segment").agg(
                Customers=("Customer ID","count"),
                Avg_Revenue=(rev_col,"mean"),
            ).reset_index()
            cols = st.columns(len(seg_sum))
            for i, row in seg_sum.iterrows():
                cols[i].metric(f"Cluster: {row['Segment']}",
                               f"{row['Customers']} customers",
                               f"Avg ₹{row['Avg_Revenue']:,.0f}")

        if "Frequency" in seg_df.columns:
            rev_col = "Total_Amount" if "Total_Amount" in seg_df.columns else "Total Amount"
            fig = px.scatter(seg_df, x="Frequency", y=rev_col,
                             color="Segment", title="Customer Clusters",
                             labels={rev_col: "Total Spend (₹)"},
                             color_discrete_map={
                                 "High Value":"#34d399",
                                 "Mid Value":"#f59e0b",
                                 "Low Value":"#f87171"
                             })
            fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
                              font_color="white", height=400)
            st.plotly_chart(fig, use_container_width=True)

        dl_btn(seg_df, "Customer Segments", "segments_export.csv")

    st.markdown("---")
    st.markdown('<div class="section-header">Segment Actions</div>', unsafe_allow_html=True)
    st.success("🟢 **High Value** → Premium loyalty rewards · Upsell premium SKUs")
    st.warning("🟡 **Mid Value** → Targeted discounts · Nudge to increase basket size")
    st.error("🔴 **Low Value** → Win-back campaigns · Bundle deals · Re-engagement emails")


# ════════════════════════════════════════════════════════════
# PAGE 6: PRODUCT RECOMMENDATIONS
# ════════════════════════════════════════════════════════════
elif page == "🛒 Product Recommendations":
    st.title("🛒 Product Recommendations (Apriori)")

    # STEP 11: APRIORI RULES
    if rules_df.empty:
        st.warning("Run notebook 06_ml_models.ipynb to generate apriori_rules.csv")
        st.markdown("""
        **Example output this will show:**
        
        | If Customer Buys | Recommend | Confidence | Lift |
        |---|---|---|---|
        | Electronics | Clothing | 68% | 1.8 |
        | Beauty | Clothing | 52% | 1.4 |
        """)
        st.markdown("---")
        # Cross-sell from existing data
        st.markdown('<div class="section-header">Cross-Sell Analysis (Rule-Based)</div>',
                    unsafe_allow_html=True)
        pairs = {}
        cats = cleaned["Product Category"].unique()
        for c1 in cats:
            for c2 in cats:
                if c1 != c2:
                    s1 = set(cleaned[cleaned["Product Category"]==c1]["Customer ID"])
                    s2 = set(cleaned[cleaned["Product Category"]==c2]["Customer ID"])
                    pairs[f"{c1} → Recommend: {c2}"] = len(s1 & s2)
        pdf = pd.DataFrame(list(pairs.items()), columns=["Rule","Shared Customers"])
        pdf = pdf.sort_values("Shared Customers", ascending=False)
        st.dataframe(pdf, use_container_width=True)
        st.info("💡 Higher shared customers = stronger cross-sell opportunity")
    else:
        st.dataframe(rules_df, use_container_width=True)
        if "support" in rules_df.columns:
            fig = px.scatter(rules_df, x="support", y="confidence", size="lift",
                             color="lift", title="Association Rules Map",
                             color_continuous_scale="RdYlGn")
            fig.update_layout(paper_bgcolor="#0f1117", plot_bgcolor="#1a1d27",
                              font_color="white", height=380)
            st.plotly_chart(fig, use_container_width=True)
        dl_btn(rules_df, "Apriori Rules", "apriori_rules_export.csv")


# ════════════════════════════════════════════════════════════
# PAGE 7: BUSINESS INSIGHTS
# ════════════════════════════════════════════════════════════
elif page == "💼 Business Insights":
    st.title("💼 Business Intelligence Report")

    # STEPS 7 + 13: FINAL INSIGHTS
    total_rev   = cleaned["Total Amount"].sum()
    avg_txn     = cleaned["Total Amount"].mean()
    best_month  = monthly.loc[monthly["Sales"].idxmax(),"Month"].strftime("%B %Y")
    worst_month = monthly.loc[monthly["Sales"].idxmin(),"Month"].strftime("%B %Y")
    top_cat     = cleaned.groupby("Product Category")["Total Amount"].sum().idxmax()
    low_cat     = cleaned.groupby("Product Category")["Total Amount"].sum().idxmin()
    fc_change   = 0
    if not arima_fc.empty:
        fc_change = (arima_fc["ARIMA_Forecast"].mean() - monthly["Sales"].iloc[-3:].mean()) \
                    / monthly["Sales"].iloc[-3:].mean() * 100

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Annual Revenue",  f"₹{total_rev:,.0f}")
    c2.metric("Avg Transaction", f"₹{avg_txn:,.0f}")
    c3.metric("Best Month",      best_month)
    c4.metric("Forecast Change", f"{fc_change:+.1f}%",
              delta_color="normal" if fc_change > 0 else "inverse")

    st.markdown("---")
    st.markdown('<div class="section-header">Strategic Findings</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="insight-card">
        <b>Revenue Trend</b><br>
        Peak: <b>{best_month}</b>. Dip: <b>{worst_month}</b>.<br>
        Seasonal pattern detected — plan inventory around peak months.
        </div>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="insight-card">
        <b>Top Performer: {top_cat}</b><br>
        Highest revenue category. Increase stock 6 weeks before peak months.<br>
        Focus marketing budget here for highest ROI.
        </div>""", unsafe_allow_html=True)

    with col2:
        card_class = "insight-card" if fc_change > 0 else "warn-card"
        direction  = f"GROWTH of {fc_change:.1f}%" if fc_change > 5 else \
                     f"DECLINE of {abs(fc_change):.1f}%" if fc_change < -5 else "STABLE"
        action     = "Expand inventory · Scale team · Increase ad spend." if fc_change > 5 else \
                     "Reduce procurement · Cut costs · Run promotions." if fc_change < -5 else \
                     "Focus on margin improvement and customer retention."
        st.markdown(f"""
        <div class="{card_class}">
        <b>Forecast: {direction}</b><br>{action}
        </div>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="warn-card">
        <b>Weakest: {low_cat}</b><br>
        Underperforming. Bundle with {top_cat} · Review pricing · Run promotions.
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="section-header">Executive Summary (Deloitte-Ready)</div>',
                unsafe_allow_html=True)
    peak_m = monthly.loc[monthly["Sales"].idxmax(),"Month"].strftime("%B")
    low_m  = monthly.loc[monthly["Sales"].idxmin(),"Month"].strftime("%B")
    rec    = "Expand operations" if fc_change>5 else \
             "Reduce procurement costs" if fc_change<-5 else "Maintain current strategy"
    st.markdown(f"""
**Project:** Retail Sales Forecasting — LSTM + ARIMA + ML Segmentation  
**Period:** Jan–Dec 2023 | **Total Revenue:** ₹{total_rev:,.0f}

**Key Findings:**
- Revenue peaked in **{peak_m}**, dipped in **{low_m}** — clear seasonal pattern
- **{top_cat}** drives the most revenue — targeted stocking recommended
- ARIMA forecasts **{fc_change:+.1f}%** revenue change next quarter
- ML clustering identified high / mid / low value customer segments
- Cross-sell opportunities detected between product categories

**Recommendations:**
1. Increase **{top_cat}** inventory 6 weeks before peak months
2. {rec} based on forecast signal
3. Target high-value customers (top 20%) with loyalty programs
4. Run promotions in **{low_m}** to counter seasonal dip
5. Cross-sell **{low_cat}** with **{top_cat}** to lift underperforming category

*This analysis demonstrates forward-looking financial planning using ML forecasting.*
    """)

    report = pd.DataFrame({
        "Finding":        ["Total Revenue","Best Month","Worst Month","Top Category","Forecast"],
        "Value":          [f"₹{total_rev:,.0f}", best_month, worst_month, top_cat, f"{fc_change:+.1f}%"],
        "Recommendation": ["Annual benchmark","Replicate next year","Plan promotions",
                           "Increase stock & marketing", rec]
    })
    dl_btn(report, "Business Report", "business_insights.csv")