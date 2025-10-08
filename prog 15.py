15. Plot a line graph using Matplotlib for a dataset column over time

import pandas as pd
import matplotlib.pyplot as plt

# Create a simple dataset
data = {
    "Date": pd.date_range(start="2023-01-01", periods=6, freq="M"),
    "Sales": [200, 220, 250, 270, 300, 320]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Plot line graph
plt.plot(df["Date"], df["Sales"], marker="o", linestyle="-")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.title("Sales Over Time")
plt.grid(True)
plt.show()
