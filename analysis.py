import pandas as pd

# 1. Read CSV file
df = pd.read_csv("sales.csv")

print("Full Data:")
print(df)

# 2. Head and Tail
print("\nFirst 2 Rows:")
print(df.head(2))

print("\nLast 2 Rows:")
print(df.tail(2))

# 3. Data Types
print("\nData Types:")
print(df.dtypes)

# 4. Summary Statistics
print("\nSummary Statistics:")
print(df.describe())

# 5. Mean Salary
print("\nMean Salary:")
print(df["Salary"].mean())

# 6. Median Salary
print("\nMedian Salary:")
print(df["Salary"].median())

# 7. Min and Max Salary
print("\nMinimum Salary:", df["Salary"].min())
print("Maximum Salary:", df["Salary"].max())

# 8. Filter rows (Salary > 55000)
high_salary = df[df["Salary"] > 55000]
print("\nSalary greater than 55000:")
print(high_salary)

# 9. Select specific columns
print("\nOnly Name and Salary:")
print(df[["Name", "Salary"]])

# 10. Save filtered result
high_salary.to_csv("high_salary.csv", index=False)

print("\nFiltered file saved as high_salary.csv")
