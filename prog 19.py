19. Customize your plot: add title, axis labels, and legend

# Another scatter with two groups
x1 = [5, 6, 7, 8, 7]
y1 = [99, 86, 87, 88, 100]

x2 = [5, 7, 8, 7, 6]
y2 = [103, 87, 94, 78, 85]

plt.scatter(x1, y1, color="red", label="Group 1")
plt.scatter(x2, y2, color="green", label="Group 2")

plt.title("Customized Scatter Plot")
plt.xlabel("Variable X")
plt.ylabel("Variable Y")
plt.legend()
plt.grid(True)
plt.show()
