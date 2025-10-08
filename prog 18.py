18. Plot a scatter plot of two numerical variables using Matplotlib

import matplotlib.pyplot as plt

# Sample data
x = [5, 7, 8, 7, 6, 9, 5, 6, 7, 8]
y = [99, 86, 87, 88, 100, 86, 103, 87, 94, 78]

# Scatter plot
plt.scatter(x, y, color="blue", marker="o")
plt.title("Scatter Plot Example")
plt.xlabel("Variable X")
plt.ylabel("Variable Y")
plt.show()
