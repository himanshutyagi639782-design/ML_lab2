8. Save a NumPy array to a .npy file and reload it

import numpy as np

# Create array
arr = np.array([10, 20, 30, 40, 50])

# Save array to .npy file
np.save("my_array.npy", arr)

# Load array back
loaded_arr = np.load("my_array.npy")

print("Original Array:", arr)
print("Loaded Array:", loaded_arr)
