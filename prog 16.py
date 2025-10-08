16. Create a bar chart showing frequency of categories in a dataset column

import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Department": ["HR", "IT", "IT", "Finance", "HR", "IT", "Finance", "HR"]
}
df = pd.DataFrame(data)

# Count frequency of each category
freq = df["Department"].value_counts()

print("Category Frequency:\n", freq)

# Bar chart
plt.bar(freq.index, freq.values, color="skyblue", edgecolor="black")
plt.xlabel("Department")
plt.ylabel("Frequency")
plt.title("Frequency of Departments")
plt.show()
