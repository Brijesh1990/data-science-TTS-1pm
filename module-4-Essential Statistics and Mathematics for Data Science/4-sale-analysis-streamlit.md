# Sales Analytics Dashboard Using Python and Streamlit

## 1. Project Overview

Project Name: Sales Data Analysis Dashboard

Technology: Python, Streamlit, Pandas, Plotly

Objective: Create an interactive dashboard to analyze company sales, revenue, profit, products, and regional performance using Excel datasets.

### Dashboard Features

- Total Revenue
- Total Profit
- Total Quantity Sold
- Total Orders
- Monthly Sales Analysis
- Product-wise Sales Analysis
- Region-wise Sales Analysis
- Revenue vs Profit Comparison
- Excel Data Upload
- Download Cleaned Data

## 2. Install Python

Download Python:

[https://www.python.org/downloads/](https://www.python.org/downloads/)

Recommended version: Python 3.11 or newer.

Check installation:

```bash
python --version
```

## 3. Install VS Code

Download:

[https://code.visualstudio.com/](https://code.visualstudio.com/)

Install the Python extension.

## 4. Create Project Folder

```text
Sales_Dashboard/
│
├── data/
│   └── sales.xlsx
│
├── app.py
│
└── requirements.txt
```

## 5. Install Required Libraries

Create requirements.txt.

```text
streamlit
pandas
numpy
plotly
openpyxl
xlsxwriter
```

Open the terminal:

```bash
cd Sales_Dashboard
```

Create virtual environment:

```bash
python -m venv venv
```

Windows activation:

```bash
venv\Scripts\activate
```

Install libraries:

```bash
pip install -r requirements.txt
```

## 6. Prepare Sample Excel Data

Create an Excel file called sales.xlsx.

Use these columns:

| Date       | Product | Region | Quantity | Sales  | Profit |
|------------|---------|--------|----------|--------|--------|
| 2024-01-15 | Laptop  | West   | 10       | 500000 | 80000  |
| 2024-02-10 | Mobile  | North  | 20       | 300000 | 45000  |
| 2024-03-12 | Tablet  | South  | 15       | 225000 | 35000  |
| 2024-04-18 | Laptop  | East   | 12       | 600000 | 100000 |
| 2024-05-20 | Mobile  | West   | 25       | 375000 | 60000  |
| 2024-06-25 | Tablet  | North  | 18       | 270000 | 40000  |

Save this file inside the data folder.

## 7. Complete Streamlit Dashboard Code

Create a Python file called app.py.

Copy the following complete code.

```python

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from io import BytesIO

# ======================================
# PAGE CONFIGURATION
# ======================================

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ======================================
# CUSTOM CSS
# ======================================

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 2px 6px rgba(0,0,0,0.04);
}

h1 {
    color: #17365d;
}

h2, h3 {
    color: #234b78;
}
.stMarkdownEllipsis p
{
color:black !important;    
}
</style>
""", unsafe_allow_html=True)

# ======================================
# HEADER
# ======================================

st.title("📊 Sales Analytics Dashboard")

st.caption(
    "Business Intelligence | Sales Performance | Data Analysis"
)

st.divider()

# ======================================
# SIDEBAR
# ======================================

st.sidebar.title("Dashboard Controls")

st.sidebar.info(
    "Upload one or more Excel files to analyze your sales."
)

uploaded_files = st.sidebar.file_uploader(
    "Upload Excel Files",
    type=["xlsx", "xls"],
    accept_multiple_files=True
)

# ======================================
# LOAD EXCEL DATA
# ======================================

def load_data(files):

    frames = []

    for file in files:

        sheets = pd.read_excel(
            file,
            sheet_name=None
        )

        for sheet_name, df in sheets.items():

            df.columns = (
                df.columns.astype(str)
                .str.strip()
                .str.lower()
                .str.replace(" ", "_")
            )

            df["source_file"] = file.name
            df["source_sheet"] = sheet_name

            frames.append(df)

    if not frames:
        return pd.DataFrame()

    return pd.concat(
        frames,
        ignore_index=True
    )


# ======================================
# SAMPLE DATA
# ======================================

def sample_data():

    data = {
        "date": [
            "2024-01-15",
            "2024-02-10",
            "2024-03-12",
            "2024-04-18",
            "2024-05-20",
            "2024-06-25",
            "2024-07-10",
            "2024-08-12",
            "2024-09-15",
            "2024-10-20",
            "2024-11-18",
            "2024-12-22"
        ],

        "product": [
            "Laptop", "Mobile", "Tablet",
            "Laptop", "Mobile", "Tablet",
            "Laptop", "Mobile", "Tablet",
            "Laptop", "Mobile", "Tablet"
        ],

        "region": [
            "West", "North", "South",
            "East", "West", "North",
            "South", "East", "West",
            "North", "South", "East"
        ],

        "quantity": [
            10, 20, 15, 12, 25, 18,
            14, 30, 22, 16, 28, 20
        ],

        "sales": [
            500000, 300000, 225000,
            600000, 375000, 270000,
            700000, 450000, 330000,
            800000, 420000, 300000
        ],

        "profit": [
            80000, 45000, 35000,
            100000, 60000, 40000,
            120000, 70000, 50000,
            130000, 65000, 45000
        ]
    }

    return pd.DataFrame(data)


# ======================================
# SELECT DATA SOURCE
# ======================================

if uploaded_files:

    try:

        df = load_data(uploaded_files)

        st.sidebar.success(
            f"{len(uploaded_files)} Excel file(s) loaded"
        )

    except Exception as e:

        st.error(f"Error reading Excel files: {e}")
        st.stop()

else:

    df = sample_data()

    st.sidebar.warning(
        "Showing sample data. Upload Excel files to analyze your data."
    )


# ======================================
# DATA CLEANING
# ======================================

required_columns = [
    "date",
    "product",
    "region",
    "quantity",
    "sales",
    "profit"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:

    st.error(
        "Missing required columns: "
        + ", ".join(missing_columns)
    )

    st.info(
        "Required columns: Date, Product, Region, "
        "Quantity, Sales and Profit."
    )

    st.stop()


df = df.dropna(subset=["date"]).copy()

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

for col in ["quantity", "sales", "profit"]:

    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

df.dropna(
    subset=[
        "date",
        "quantity",
        "sales",
        "profit"
    ],
    inplace=True
)

df = df.drop_duplicates()

df["product"] = (
    df["product"].fillna("Unknown").astype(str)
)

df["region"] = (
    df["region"].fillna("Unknown").astype(str)
)

if df.empty:

    st.error("No valid sales records found.")

    st.stop()


# ======================================
# CREATE DATE FEATURES
# ======================================

df["year"] = df["date"].dt.year

df["month"] = df["date"].dt.month

df["month_name"] = df["date"].dt.strftime("%b")

df["year_month"] = (
    df["date"].dt.to_period("M").astype(str)
)

df["quarter"] = (
    df["date"].dt.to_period("Q").astype(str)
)


# ======================================
# SIDEBAR FILTERS
# ======================================

st.sidebar.subheader("Data Filters")

years = sorted(df["year"].unique())

selected_years = st.sidebar.multiselect(
    "Select Year",
    years,
    default=years
)

regions = sorted(df["region"].unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

products = sorted(df["product"].unique())

selected_products = st.sidebar.multiselect(
    "Select Product",
    products,
    default=products
)

filtered_df = df[
    df["year"].isin(selected_years)
    & df["region"].isin(selected_regions)
    & df["product"].isin(selected_products)
].copy()

if filtered_df.empty:

    st.warning("No records match the selected filters.")

    st.stop()


# ======================================
# KPI CALCULATIONS
# ======================================

total_revenue = filtered_df["sales"].sum()

total_profit = filtered_df["profit"].sum()

total_quantity = filtered_df["quantity"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0
    else 0
)

if "order_id" in filtered_df.columns:

    total_orders = filtered_df["order_id"].nunique()

else:

    total_orders = len(filtered_df)


# ======================================
# KPI DASHBOARD
# ======================================

st.subheader("Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

col3.metric(
    "Quantity Sold",
    f"{total_quantity:,.0f}"
)

col4.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

st.caption(
    f"Number of orders/records: {total_orders:,}"
)

st.divider()


# ======================================
# YEARLY SALES TREND
# ======================================

st.subheader("📈 Yearly Sales Trend")

yearly_sales = (
    filtered_df.groupby("year")["sales"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    yearly_sales,
    x="year",
    y="sales",
    markers=True,
    title="Year-wise Revenue",
    template="plotly_white"
)

fig1.update_traces(
    line_color="#2563eb",
    line_width=3
)

st.plotly_chart(
    fig1,
    use_container_width=True
)


# ======================================
# MONTHLY SALES
# ======================================

st.subheader("📅 Monthly Sales Analysis")

monthly_sales = (
    filtered_df.groupby("year_month")["sales"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    monthly_sales,
    x="year_month",
    y="sales",
    color="sales",
    title="Monthly Revenue",
    template="plotly_white"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# ======================================
# PRODUCT ANALYSIS
# ======================================

col1, col2 = st.columns(2)

with col1:

    st.subheader("🏆 Product-wise Sales")

    product_sales = (
        filtered_df.groupby("product")["sales"]
        .sum()
        .reset_index()
        .sort_values("sales", ascending=False)
    )

    fig3 = px.bar(
        product_sales,
        x="product",
        y="sales",
        color="product",
        title="Revenue by Product",
        template="plotly_white"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )


# ======================================
# REGION ANALYSIS
# ======================================

with col2:

    st.subheader("🌍 Region-wise Sales")

    region_sales = (
        filtered_df.groupby("region")["sales"]
        .sum()
        .reset_index()
    )

    fig4 = px.pie(
        region_sales,
        names="region",
        values="sales",
        hole=0.4,
        title="Revenue Distribution by Region"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )


# ======================================
# REVENUE VS PROFIT
# ======================================

st.subheader("💰 Revenue vs Profit")

financial_data = (
    filtered_df.groupby("year")[
        ["sales", "profit"]
    ]
    .sum()
    .reset_index()
)

financial_data = financial_data.melt(
    id_vars="year",
    var_name="Metric",
    value_name="Amount"
)

fig5 = px.bar(
    financial_data,
    x="year",
    y="Amount",
    color="Metric",
    barmode="group",
    title="Annual Revenue and Profit Comparison",
    template="plotly_white"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)


# ======================================
# QUARTERLY SALES
# ======================================

st.subheader("📊 Quarterly Sales Performance")

quarterly_sales = (
    filtered_df.groupby("quarter")["sales"]
    .sum()
    .reset_index()
)

fig6 = px.bar(
    quarterly_sales,
    x="quarter",
    y="sales",
    color="sales",
    title="Quarterly Revenue",
    template="plotly_white"
)

st.plotly_chart(
    fig6,
    use_container_width=True
)


# ======================================
# BUSINESS INSIGHTS
# ======================================

st.subheader("💡 Business Insights")

best_product = (
    product_sales.iloc[0]["product"]
    if not product_sales.empty
    else "Unavailable"
)

best_region = (
    region_sales.loc[
        region_sales["sales"].idxmax(),
        "region"
    ]
    if not region_sales.empty
    else "Unavailable"
)

st.success(
    f"Top performing product: {best_product}"
)

st.info(
    f"Highest revenue region: {best_region}"
)

st.write(
    f"Total revenue generated: ₹{total_revenue:,.2f}"
)

st.write(
    f"Total profit generated: ₹{total_profit:,.2f}"
)

st.write(
    f"Overall profit margin: {profit_margin:.2f}%"
)


# ======================================
# DATA TABLE
# ======================================

st.subheader("📋 Sales Data Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)


# ======================================
# DOWNLOAD CLEANED EXCEL DATA
# FIXED VERSION USING BytesIO
# ======================================

st.subheader("📥 Download Sales Report")

output = BytesIO()

with pd.ExcelWriter(
    output,
    engine="xlsxwriter"
) as writer:

    filtered_df.to_excel(
        writer,
        index=False,
        sheet_name="Sales_Data"
    )

    yearly_sales.to_excel(
        writer,
        index=False,
        sheet_name="Yearly_Sales"
    )

    monthly_sales.to_excel(
        writer,
        index=False,
        sheet_name="Monthly_Sales"
    )

    product_sales.to_excel(
        writer,
        index=False,
        sheet_name="Product_Analysis"
    )

    region_sales.to_excel(
        writer,
        index=False,
        sheet_name="Region_Analysis"
    )

    quarterly_sales.to_excel(
        writer,
        index=False,
        sheet_name="Quarterly_Sales"
    )

excel_data = output.getvalue()

st.download_button(
    label="📥 Download Complete Excel Report",
    data=excel_data,
    file_name="Sales_Analysis_Report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)


# ======================================
# FOOTER
# ======================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">
        Sales Analytics Dashboard |
        Built with Python, Streamlit and Plotly
    </div>
    """,
    unsafe_allow_html=True
)

```

## 8. Run the Dashboard

Open the terminal inside your project folder.

Run:

```bash
streamlit run app.py
```

Your dashboard will automatically open in your browser.

Usually the local address is:

```text
http://localhost:8501
```

## 9. Dashboard Sections

| Dashboard Section | Purpose |
|-------------------|---------|
| KPI Cards | Revenue, profit, quantity and margin |
| Yearly Sales | Annual sales performance |
| Monthly Sales | Monthly revenue trends |
| Product Analysis | Best-selling products |
| Region Analysis | Regional performance |
| Revenue vs Profit | Financial comparison |
| Quarterly Analysis | Quarterly performance |
| Business Insights | Automatic summary |
| Data Records | View filtered records |
| Excel Download | Export cleaned data |

## 10. Expected Output

After running the application, you will have a dashboard with:

- Interactive charts
- Hoverable sales values
- Year filters
- Region filters
- Product filters
- Financial KPI cards
- Excel upload support
- Excel download support

The dashboard starts with sample data, so you can test it even before uploading your company's Excel files.

## 11. Important Data Requirements

The uploaded Excel files should contain these columns:

```text
Date
Product
Region
Quantity
Sales
Profit
```

The current version expects these columns in every uploaded sheet.

If your real Excel files have different column names, update the column mapping before running the dashboard.

Missing financial values are excluded from the analysis rather than automatically replaced with invented values.

## 12. Final Project Structure

```text
Sales_Dashboard/
│
├── data/
│   └── sales.xlsx
│
├── app.py
│
├── requirements.txt
│
└── venv/
```

## 13. Next Phase: Task 2

### Sales Forecasting for 2027–2028

Once Task 1 is completed, extend this dashboard with:

- Linear Regression
- Random Forest
- XGBoost
- ARIMA/SARIMA
- 2027 Sales Forecast
- 2028 Sales Forecast
- Probability of Sales Growth
- Forecast Confidence Intervals
- Actual vs Predicted Sales
- Sales Prediction Dashboard

Final objective: Build a complete Sales Analytics and Forecasting System using Python and Streamlit.