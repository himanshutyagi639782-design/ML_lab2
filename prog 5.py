5. Reshape a 1D NumPy array of 12 elements into a 3x4 matrix.

import numpy as np

# Create a 1D array with 12 elements
arr_1d = np.arange(1, 13)  # Values from 1 to 12

# Reshape to 3x4 matrix
arr_2d = arr_1d.reshape(3, 4)

print("Original 1D Array:\n", arr_1d)
print("\nReshaped 3x4 Matrix:\n", arr_2d)
