
import numpy as np  # Import NumPy library for array operations

# Display program heading
print("=" * 45)
print("       SCIENTIFIC DATA PROCESSING TOOL")
print("=" * 45)

# STEP 1: Take number of readings from user
n = int(input("How many readings do you want to enter? "))

# STEP 2: Create an empty Python list
values = []  # List to store experimental readings

# STEP 3: Take decimal readings one by one
for i in range(n):  # Loop runs n times
    reading = float(input(f"Enter reading {i+1}: "))
    values.append(reading)  # Add reading to the list

# STEP 4: Convert Python list into NumPy array
readings = np.array(values)

# STEP 5: Display original array
print("\n--- Array Details ---")

print("Original Readings:", readings)

# STEP 6: Display array properties
print("Dimensions (ndim):", readings.ndim)
print("Shape:", readings.shape)
print("Total Items (size):", readings.size)
print("Data Type (dtype):", readings.dtype)

# STEP 7: Create a baseline array of zeros
baseline = np.zeros(n)

print("Baseline (Zeros):", baseline)

# STEP 8: Take adjustment value from user
print("\n--- Adjust Readings ---")

offset = float(input("Enter adjustment value to add (e.g., 2.5): "))

# STEP 9: Take multiplier value from user
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

# STEP 10: Perform vectorized addition
adjusted_add = readings + offset

# STEP 11: Perform vectorized multiplication
adjusted_multiply = readings * factor

# STEP 12: Display adjusted arrays
print("\n--- Adjusted Arrays ---")

print(f"After adding {offset}:", adjusted_add)

print(f"After multiplying by {factor}:", adjusted_multiply)

print("=" * 45)
