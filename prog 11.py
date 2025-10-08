11. Create a Pandas DataFrame using a dictionary of lists

import pandas as pd

# Dictionary of lists
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [24, 27, 22, 32],
    "City": ["New York", "London", "Paris", "Tokyo"]
}

# Create DataFrame
df = pd.DataFrame(data)

print(df)
