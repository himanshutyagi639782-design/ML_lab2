7. Use slicing to extract a subarray from a larger 2D NumPy array

import numpy as np

# Create a 2D array
arr = np.array([[1, 2, 3, 4, 5],
                [6, 7, 8, 9, 10],
                [11, 12, 13, 14, 15],
                [16, 17, 18, 19, 20]])

print("Original Array:\n", arr)

# Extract subarray: rows 1 to 3 and columns 2 to 4
sub_arr = arr[1:3, 2:5]

print("\nSubarray:\n", sub_arr)
