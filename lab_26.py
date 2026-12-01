
import numpy as np

print("=" * 40)
print("       IMAGE DATA PROCESSING TOOL")
print("=" * 40)

pixels = np.arange(10, 161, 10)
image = pixels.reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(image)

print("Shape      :", image.shape)
print("Dimensions :", image.ndim)

print("\n--- 2. Pixel Indexing ---")

print("Top-left pixel [0, 0]:", image[0, 0])
print("Bottom-right [-1, -1]:", image[-1, -1])

row = int(input("Enter row index (0-3) to inspect: "))
col = int(input("Enter column index (0-3) to inspect: "))

if 0 <= row < 4 and 0 <= col < 4:
    print(f"Pixel at ({row}, {col}):", image[row, col])
else:
    print("Invalid row or column index!")

print("\n--- 3. Slicing & Cropping ---")

column = int(input("Enter column index (0-3) to extract full column: "))

if 0 <= column < 4:
    print(f"Column {column} pixels:", image[:, column])
else:
    print("Invalid column index!")

crop = image[0:2, 0:2].copy()

print("\nCropped Top-Left 2x2 Region:")
print(crop)

brightness = int(input("Enter brightness value to add (e.g., 25): "))

brightened = crop + brightness

print("Brightened Crop:")
print(brightened)

print("Original Image Top-Left [0, 0] Still Unchanged:",
      image[0, 0])

print("\n--- 4. Reshaping & Orientation ---")

reshaped = image.reshape(2, 8)

print("Reshaped (2x8):")
print(reshaped)

print("Transposed (.T):")
print(image.T)

flattened = image.flatten()

print("Flattened Back to 1D:")
print(flattened)

print("Flattened Shape:", flattened.shape)

print("=" * 40)
