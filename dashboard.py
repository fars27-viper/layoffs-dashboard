import streamlit as st
import pandas as pd

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("layoffs.csv")

# -----------------------------
# CLEAN DATE COLUMN
# -----------------------------
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Create a YYYY-MM month column
df['month_period'] = df['date'].dt.to_period('M').astype(str)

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
# UI LAYOUT
# -----------------------------
st.title("Layoff Dashboard (Working Version)")

# Month selector
months = sorted(df['month_period'].dropna().unique())
selected_month = st.selectbox("Select Month", months)

# Filter by month
filtered = df[df['month_period'] == selected_month]

# -----------------------------
# DISPLAY COMPANIES
# -----------------------------
st.subheader(f"Companies with Layoffs in {selected_month}")
st.dataframe(filtered[['company', 'total_laid_off', 'industry', 'location', 'risk_level']])

# -----------------------------
# HIGH RISK COMPANIES SECTION
# -----------------------------
st.subheader("High Risk Companies (20%+ layoffs)")

high_risk = filtered[filtered['risk_level'].str.contains("High")]

if high_risk.empty:
    st.write("No high-risk companies this month.")
else:
    st.table(high_risk[['company', 'total_laid_off', 'industry', 'location']])

# -----------------------------
# BAR CHART
# -----------------------------
st.subheader("Layoff Count by Company")
company_counts = filtered['company'].value_counts().reset_index()
company_counts.columns = ['company', 'layoff_count']
st.bar_chart(company_counts.set_index('company'))
