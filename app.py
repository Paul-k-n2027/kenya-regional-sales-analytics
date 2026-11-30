import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

# Page configuration
st.set_page_config(page_title="Kenya Sales Analytics Dashboard", layout="wide")

st.title("📊 Kenya Sales Analytics Dashboard")
st.markdown(
    "Filter by product category and Kenyan region to explore live metrics."
)


# 1. Generate sample dataset in KSh
@st.cache_data
def load_data():
  np.random.seed(42)
  dates = pd.date_range("2026-01-01", periods=120)
  categories = np.random.choice(
      ["Electronics", "Agri-Inputs", "FMCG & Groceries", "Apparel"], 120
  )
  regions = np.random.choice(["Nairobi", "Nakuru", "Mombasa", "Kisumu"], 120)
  sales = np.random.randint(5000, 150000, 120)
  return pd.DataFrame({
      "Date": dates,
      "Category": categories,
      "Region": regions,
      "Sales (KSh)": sales,
  })


df = load_data()

# 2. Sidebar Interactive Filters
st.sidebar.header("Filter Options")
selected_regions = st.sidebar.multiselect(
    "Select Region:",
    options=["Nairobi", "Nakuru", "Mombasa", "Kisumu"],
    default=["Nairobi", "Nakuru", "Mombasa", "Kisumu"],
)

selected_categories = st.sidebar.multiselect(
    "Select Category:",
    options=df["Category"].unique(),
    default=df["Category"].unique(),
)

# Apply filters
filtered_df = df[
    (df["Region"].isin(selected_regions))
    & (df["Category"].isin(selected_categories))
]

# 3. Key Performance Indicators (KPIs)
col1, col2, col3 = st.columns(3)
total_sales = filtered_df["Sales (KSh)"].sum()
avg_sales = filtered_df["Sales (KSh)"].mean() if not filtered_df.empty else 0

col1.metric("Total Revenue", f"KSh {total_sales:,.0f}")
col2.metric("Average Order Value", f"KSh {avg_sales:,.0f}")
col3.metric("Total Transactions", f"{len(filtered_df):,}")

st.divider()

# 4. Interactive Charts
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
  st.subheader("Revenue by Region (KSh)")
  region_summary = filtered_df.groupby("Region", as_index=False)[
      "Sales (KSh)"
  ].sum()
  fig_bar = px.bar(
      region_summary,
      x="Region",
      y="Sales (KSh)",
      color="Region",
      text_auto=".2s",
  )
  st.plotly_chart(fig_bar, use_container_width=True)

with chart_col2:
  st.subheader("Sales by Category (KSh)")
  cat_summary = filtered_df.groupby("Category", as_index=False)[
      "Sales (KSh)"
  ].sum()
  fig_pie = px.pie(
      cat_summary,
      names="Category",
      values="Sales (KSh)",
      hole=0.4,
  )
  st.plotly_chart(fig_pie, use_container_width=True)

# 5. Trend Line & Data Table
st.subheader("Daily Sales Trend")
fig_line = px.line(filtered_df, x="Date", y="Sales (KSh)", color="Region")
st.plotly_chart(fig_line, use_container_width=True)

with st.expander("View Filtered Transactions"):
  st.dataframe(filtered_df, use_container_width=True)
