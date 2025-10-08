13. Add a new column to a DataFrame based on an existing column’s values.

import pandas as pd

# Sample DataFrame
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [24, 27, 22, 32],
    "City": ["New York", "London", "Paris", "Tokyo"]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# Add a new column "Age_Group" based on Age values
df["Age_Group"] = df["Age"].apply(lambda x: "Young" if x < 25 else "Adult")

print("\nDataFrame with new column:\n", df)
