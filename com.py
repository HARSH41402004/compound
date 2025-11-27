# app.py
import streamlit as st
import pandas as pd

# ------------------ Streamlit Page Config ------------------
st.set_page_config(
    page_title="Compound Interest Calculator",
    page_icon="💰",
    layout="centered"
)

# ------------------ App Title ------------------
st.title("💰 Compound Interest Calculator")
st.write("Calculate your investment growth using compound interest.")

# ------------------ User Inputs ------------------
st.header("Enter Your Details")

col1, col2 = st.columns(2)
with col1:
    principal = st.number_input("Initial Investment (₹)", min_value=0.0, value=10000.0, step=100.0)
with col2:
    rate = st.number_input("Annual Interest Rate (%)", min_value=0.0, value=8.0, step=0.1)

col3, col4 = st.columns(2)
with col3:
    years = st.number_input("Investment Duration (Years)", min_value=1, value=10, step=1)
with col4:
    comp_freq = st.selectbox(
        "Compounding Frequency",
        ["Yearly", "Half-Yearly", "Quarterly", "Monthly", "Daily"]
    )

# ------------------ Frequency Map ------------------
freq_map = {
    "Yearly": 1,
    "Half-Yearly": 2,
    "Quarterly": 4,
    "Monthly": 12,
    "Daily": 365
}
n = freq_map[comp_freq]

# ------------------ Calculation ------------------
rate_decimal = rate / 100

# Formula: A = P (1 + r/n)^(nt)
amount = principal * (1 + rate_decimal / n) ** (n * years)
interest_earned = amount - principal

# ------------------ Show Results ------------------
st.header("📊 Results")

st.metric("Final Amount (₹)", f"{amount:,.2f}")
st.metric("Total Interest Earned (₹)", f"{interest_earned:,.2f}")

# ------------------ Yearly Breakdown Table ------------------
st.subheader("📅 Year-by-Year Growth")

data = []
for t in range(1, years + 1):
    value = principal * (1 + rate_decimal / n) ** (n * t)
    data.append([t, round(value, 2)])

df = pd.DataFrame(data, columns=["Year", "Amount (₹)"])
st.dataframe(df, use_container_width=True)

# ------------------ Chart ------------------
st.subheader("📈 Growth Chart")
st.line_chart(df.set_index("Year"))

# ------------------ Download Button ------------------
csv = df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download Yearly Growth (CSV)",
    data=csv,
    file_name="compound_interest_growth.csv",
    mime="text/csv"
)

st.caption("Made with ❤️ using Streamlit")
