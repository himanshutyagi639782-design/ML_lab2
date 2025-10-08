20. Save a Matplotlib plot to a file and display inline in Jupyter Notebook

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 40]

plt.plot(x, y, marker="o", label="Line")
plt.title("Line Plot Example")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.legend()

# Save to file (PNG format)
plt.savefig("line_plot.png", dpi=300)

# Show inline (works in Jupyter Notebook)
plt.show()
