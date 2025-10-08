17. Generate a histogram of a numerical column from a dataset using Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Salary": [40000, 45000, 50000, 52000, 60000, 62000, 70000, 72000, 75000, 80000]
}
df = pd.DataFrame(data)

# Histogram of Salary column
plt.hist(df["Salary"], bins=5, color="orange", edgecolor="black")
plt.xlabel("Salary Range")
plt.ylabel("Frequency")
plt.title("Salary Distribution")
plt.show()
