14. Group data by a categorical column and calculate the average of numeric columns

import pandas as pd

# Sample DataFrame
data = {
    "Department": ["HR", "IT", "IT", "HR", "Finance", "Finance"],
    "Employee": ["Alice", "Bob", "Charlie", "David", "Eve", "Frank"],
    "Salary": [50000, 60000, 65000, 52000, 70000, 72000],
    "Experience": [2, 5, 4, 3, 7, 6]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# Group by Department and calculate average Salary & Experience
grouped = df.groupby("Department")[["Salary", "Experience"]].mean()

print("\nAverage by Department:\n", grouped)
