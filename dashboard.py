import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# LOAD & CLEAN DATA
# -----------------------------
df = pd.read_csv("layoffs.csv")

# Clean date
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df['month_period'] = df['date'].dt.to_period('M').astype(str)

# Replace None/NaN values
df['total_laid_off'] = df['total_laid_off'].fillna(0)
df['industry'] = df['industry'].fillna("Unknown")
df['location'] = df['location'].fillna("Unknown")
df['percentage_laid_off'] = df['percentage_laid_off'].fillna(0)

# -----------------------------
# RISK SCORING LOGIC
# -----------------------------
def classify_risk(row):
    if row['percentage_laid_off'] >= 0.20:
        return "High Risk 🔴"
    elif row['percentage_laid_off'] >= 0.05:
        return "Medium Risk 🟠"
    else:
        return "Low Risk 🟢"

df['risk_level'] = df.apply(classify_risk, axis=1)

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("Filters")

# Month filter
months = sorted(df['month_period'].dropna().unique())
selected_month = st.sidebar.selectbox("Select Month", months)

# Industry filter
industries = sorted(df['industry'].unique())
selected_industry = st.sidebar.multiselect("Industry", industries, default=industries)

# Country filter (extract from location)
df['country_clean'] = df['location'].apply(lambda x: x.split(",")[-1].strip())
countries = sorted(df['country_clean'].unique())
selected_country = st.sidebar.multiselect("Country", countries, default=countries)

# Risk filter
risk_options = ["High Risk 🔴", "Medium Risk 🟠", "Low Risk 🟢"]
selected_risk = st.sidebar.multiselect("Risk Level", risk_options, default=risk_options)

# -----------------------------
# APPLY FILTERS
# -----------------------------
filtered = df[
    (df['month_period'] == selected_month) &
    (df['industry'].isin(selected_industry)) &
    (df['country_clean'].isin(selected_country)) &
    (df['risk_level'].isin(selected_risk))
]

# -----------------------------
# KPI CARDS
# -----------------------------
st.title("Layoff Dashboard (Enhanced Version)")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Companies", len(filtered))
col2.metric("Total Layoffs", int(filtered['total_laid_off'].sum()))
col3.metric("High Risk", len(filtered[filtered['risk_level'].str.contains("High")]))
col4.metric("Medium Risk", len(filtered[filtered['risk_level'].str.contains("Medium")]))

# -----------------------------
# MAIN TABLE
# -----------------------------
st.subheader(f"Companies with Layoffs in {selected_month}")
st.dataframe(filtered[['company', 'total_laid_off', 'industry', 'location', 'risk_level']])

# -----------------------------
# HIGH RISK SECTION
# -----------------------------
st.subheader("High Risk Companies (20%+ layoffs)")

high_risk = filtered[filtered['risk_level'].str.contains("High")]

if high_risk.empty:
    st.info("No high-risk companies this month.")
else:
    st.table(high_risk[['company', 'total_laid_off', 'industry', 'location']])

# -----------------------------
# BAR CHART
# -----------------------------
st.subheader("Layoff Count by Company")
company_counts = filtered['company'].value_counts().reset_index()
company_counts.columns = ['company', 'layoff_count']

fig_bar = px.bar(company_counts, x='company', y='layoff_count', title="Layoff Count by Company")
st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# TREND LINE CHART
# -----------------------------
st.subheader("Layoff Trend Over Time")

trend = df.groupby('month_period')['total_laid_off'].sum().reset_index()

fig_trend = px.line(trend, x='month_period', y='total_laid_off',
                    title="Total Layoffs Over Time",
                    markers=True)

st.plotly_chart(fig_trend, use_container_width=True)
