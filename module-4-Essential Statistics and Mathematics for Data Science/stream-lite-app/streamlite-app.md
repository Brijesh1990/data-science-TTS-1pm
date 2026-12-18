# pip install streamlit
# streamlit --version
# Your first Streamlit application

**Create a Python file called app.py**

```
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

```

5. Important Streamlit functions

**Function**
	
**Purpose**

st.title()
	

Displays a main title

st.header()
	

Displays a heading

st.write()
	

Displays text or data

st.dataframe()
	

Displays interactive tables

st.metric()
	

Displays KPI cards

st.button()
	

Creates a button

st.selectbox()
	

Creates a dropdown

st.multiselect()
	

Allows multiple selections

st.file_uploader()
	

Uploads files

st.sidebar
	

Creates a sidebar

st.plotly_chart()
	

Displays interactive charts

st.download_button()
	
Downloads files


# Create a sales dashboard

**dashboard.py**


```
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

```

# start app in streamlite 

```
streamlit run dashboard.py

```

# streamlit app with all features 

1. KPI Cards – Total Revenue, Total Profit, Total Sales, and Profit Margin.

2. Sidebar Filters – Filter by product and sales range.

3. Interactive Charts – Sales comparison, profit comparison, and pie chart.

4. Profit Analysis – Calculate profit margins for each product.

5. Data Table – Searchable-style data exploration with sorting.

6. Download Report – Export sales records to CSV.

7. Upload Dataset – Upload your own CSV file.

8. Custom Styling – Professional dashboard design.


# dashboard1.py 

```

import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
.stMetric p 
{
color:black !important;    
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("📊 Sales Analytics Dashboard")
st.caption("Monitor revenue, profit and product performance")

# Sample data
data = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Sales": [500000, 300000, 200000],
    "Profit": [80000, 45000, 30000]
}

df = pd.DataFrame(data)

# Upload custom dataset
st.sidebar.header("⚙️ Dashboard Settings")

uploaded_file = st.sidebar.file_uploader(
    "Upload Sales CSV",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

# Validate columns
required_columns = {"Product", "Sales", "Profit"}

if not required_columns.issubset(df.columns):
    st.error("CSV must contain Product, Sales and Profit columns.")
    st.stop()

# Clean data
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
df = df.dropna(subset=["Product", "Sales", "Profit"])

# Sidebar filters
st.sidebar.subheader("🔍 Filters")

products = st.sidebar.multiselect(
    "Select Products",
    options=df["Product"].unique(),
    default=df["Product"].unique()
)

min_sales = float(df["Sales"].min())
max_sales = float(df["Sales"].max())

sales_range = st.sidebar.slider(
    "Sales Range",
    min_value=min_sales,
    max_value=max_sales,
    value=(min_sales, max_sales)
)

filtered_df = df[
    (df["Product"].isin(products)) &
    (df["Sales"].between(sales_range[0], sales_range[1]))
].copy()

# Calculations
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_products = filtered_df["Product"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales > 0 else 0
)

# KPI Section
st.subheader("📌 Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{total_sales:,.0f}"
)

col2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

col3.metric(
    "Products",
    total_products
)

col4.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

st.divider()

# Charts
st.subheader("📈 Sales & Profit Analysis")

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        filtered_df,
        x="Product",
        y="Sales",
        color="Product",
        title="Product-wise Revenue",
        text_auto=".2s"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        filtered_df,
        x="Product",
        y="Profit",
        color="Product",
        title="Product-wise Profit",
        text_auto=".2s"
    )
    st.plotly_chart(fig, use_container_width=True)

# Pie chart
col3, col4 = st.columns(2)

with col3:
    fig = px.pie(
        filtered_df,
        names="Product",
        values="Sales",
        title="Revenue Contribution",
        hole=0.4
    )
    st.plotly_chart(fig, use_container_width=True)

with col4:
    fig = px.scatter(
        filtered_df,
        x="Sales",
        y="Profit",
        size="Sales",
        color="Product",
        title="Sales vs Profit Analysis"
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# Profit margin analysis
st.subheader("💰 Product Profitability")

filtered_df["Profit Margin (%)"] = (
    filtered_df["Profit"] /
    filtered_df["Sales"].replace(0, float("nan")) * 100
).fillna(0)

st.dataframe(
    filtered_df.style.format({
        "Sales": "₹{:,.0f}",
        "Profit": "₹{:,.0f}",
        "Profit Margin (%)": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)

# Best performing product
if not filtered_df.empty:
    best_product = filtered_df.loc[
        filtered_df["Sales"].idxmax(), "Product"
    ]

    st.success(
        f"🏆 Best Performing Product: {best_product}"
    )
else:
    st.warning("No records match the selected filters.")

# Download report
st.subheader("📥 Download Reports")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sales Report (CSV)",
    data=csv,
    file_name="sales_report.csv",
    mime="text/csv"
)

# Footer
st.divider()

st.caption(
    "Sales Analytics Dashboard | Built with Python, Streamlit, Pandas & Plotly"
)


```

# run app 
# python -m run streamlit dashboard1.py

# samples data 

![alt text](image.png)