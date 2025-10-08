12. Filter rows in a DataFrame where a specific column value is greater than a threshold.

import pandas as pd

# Sample DataFrame
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [24, 27, 22, 32],
    "City": ["New York", "London", "Paris", "Tokyo"]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# Filter rows where Age > 25
filtered_df = df[df["Age"] > 25]

print("\nFiltered DataFrame (Age > 25):\n", filtered_df)
