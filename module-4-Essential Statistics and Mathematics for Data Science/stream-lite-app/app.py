import streamlit as st

# Application title
st.title("My First Streamlit App")

# Display text
st.write("Welcome to Python Dashboard!")

# Display heading
st.header("Sales Analysis")

# Display information
st.success("Application Started Successfully!")

# Display a number
st.metric(
    label="Total Sales",
    value="₹5,00,000",
    delta="10%"
)