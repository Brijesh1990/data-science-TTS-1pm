import streamlit as st
import pandas as pd

st.title("Sales Dashboard")

# Sample data
data = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Sales": [500000, 300000, 200000],
    "Profit": [80000, 45000, 30000]
}

df = pd.DataFrame(data)

# KPI
total_sales = df["Sales"].sum()

st.metric(
    "Total Revenue",
    f"₹{total_sales:,}"
)

# Show table
st.subheader("Sales Records")

st.dataframe(df)

# Display chart
st.subheader("Product Sales")

st.bar_chart(
    df.set_index("Product")["Sales"]
)


