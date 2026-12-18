**Case Study:**
Employee Salary Analysis
Scenario: A company wants to analyze employee salaries using Python statistical concepts to understand average salary, salary variations, and employee salary distribution.

1. Sample Dataset

Employee	Department	     Salary
Rahul	      IT	         45000
Priya	      HR	         35000
Amit	      IT	         55000
Neha	      Sales	         40000
Karan	      HR	         30000
Riya	      IT	         60000
Jay	Sales	                 50000
Meena	      HR	         35000


**2. Practical Tasks**

1. Calculate average employee salary (Mean).
2. Find the middle salary (Median).
3. Find the most repeated salary (Mode).
4. Find the highest and lowest salary.
5. Calculate salary variance and standard deviation.
6. Find department-wise average salary.
7. Create a bar chart of employee salaries.
8. Export employee data into Excel.

**python**

```
import pandas as pd
import statistics as st
import matplotlib.pyplot as plt

# Dataset
data = {
    "Employee": ["Rahul", "Priya", "Amit", "Neha",
                 "Karan", "Riya", "Jay", "Meena"],
    "Department": ["IT", "HR", "IT", "Sales",
                   "HR", "IT", "Sales", "HR"],
    "Salary": [45000, 35000, 55000, 40000,
               30000, 60000, 50000, 35000]
}

df = pd.DataFrame(data)

# Statistical calculations
salary = df["Salary"]

print("Mean:", st.mean(salary))
print("Median:", st.median(salary))
print("Mode:", st.mode(salary))
print("Maximum:", max(salary))
print("Minimum:", min(salary))
print("Variance:", st.variance(salary))
print("Standard Deviation:", st.stdev(salary))

# Department-wise average salary
print("\nDepartment-wise Average:")
print(df.groupby("Department")["Salary"].mean())

# Visualization
plt.bar(df["Employee"], salary)
plt.title("Employee Salary Analysis")
plt.xlabel("Employee")
plt.ylabel("Salary")
plt.show()

# Excel Export
df.to_excel("employee_salary.xlsx", index=False)

```