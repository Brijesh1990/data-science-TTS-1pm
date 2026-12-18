# monthly expense analysis

```
A family wants to analyze its monthly expenses using Excel and Python. First, create an Excel file containing expense records and summary formulas. Then read the Excel file in Python, calculate statistical values, and visualize the expenses.

```

# Create Your Own Excel Dataset
Create an Excel file named monthly_expenses.xlsx.

# Sheet 1: Expense_Data.xlsx

Month	           Category	              Amount

January	           Food	                  5000
January	          Rent	                  10000
February	      Shopping	              3000
February	      Food	                  4500
March	          Rent	                  10000
March	          Travel	              2500
April	          Food	                  5500
April	         Shopping	              4000
May	             Travel	                  3500
May	             Food	                  4800


# Sheet 2: Expense_Summary

Create these Excel calculations using formulas:

Summary	Excel Formula

Total Expenses	=SUM(C2:C11)
Average Expense	=AVERAGE(C2:C11)
Maximum Expense	=MAX(C2:C11)
Minimum Expense	=MIN(C2:C11)
Median Expense	=MEDIAN(C2:C11)
Expense Count	=COUNT(C2:C11)
Standard Deviation	=STDEV.S(C2:C11)

Also create a category-wise summary using SUMIF().

**Example:**
=SUMIF(B2:B11,"Food",C2:C11)


# 3. Practical Tasks

1. Create the Excel dataset manually.
2. Add summary formulas in Excel.
3. Read Excel data using Pandas.
4. Calculate Mean, Median and Mode.
5. Calculate Variance and Standard Deviation.
6. Find the highest and lowest expenses.
7. Calculate category-wise total expenses.
8. Visualize expenses using Matplotlib and Seaborn.

# python 

```
import pandas as pd
import statistics as st
import matplotlib.pyplot as plt
import seaborn as sns

# Read Excel file
df = pd.read_excel("monthly_expenses.xlsx",
                   sheet_name="Expense_Data")

print(df)

# Statistical calculations
amount = df["Amount"]

print("Mean:", st.mean(amount))
print("Median:", st.median(amount))
print("Mode:", st.multimode(amount))
print("Maximum:", max(amount))
print("Minimum:", min(amount))
print("Variance:", st.variance(amount))
print("Standard Deviation:", st.stdev(amount))

# Category-wise summary
summary = df.groupby("Category")["Amount"].sum()

print("\nCategory-wise Expenses:")
print(summary)

# Bar chart
summary.plot(kind="bar", title="Category-wise Expenses")
plt.xlabel("Category")
plt.ylabel("Total Amount")
plt.show()

# Histogram
plt.hist(amount, bins=5, edgecolor="black")
plt.title("Monthly Expense Distribution")
plt.xlabel("Expense Amount")
plt.ylabel("Frequency")
plt.show()

# Pie chart
summary.plot(kind="pie", autopct="%1.1f%%")
plt.title("Expense Percentage")
plt.ylabel("")
plt.show()

# Box plot
sns.boxplot(x=amount)
plt.title("Expense Variation")
plt.show()

```