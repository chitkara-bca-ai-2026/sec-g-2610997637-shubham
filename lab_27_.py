import numpy as np

print("----------------------------------------")
print("      DATA ANALYSIS & VARIATION TOOL    ")
print("----------------------------------------")
print()

n = int(input("How many values do you want to analyze? "))

values = []
for i in range(1, n + 1):
    val = float(input(f"Enter value {i}: "))
    values.append(val)

data = np.array(values)

total_sum = np.sum(data)
mean_val = np.mean(data)
min_val = np.min(data)
max_val = np.max(data)

variance_val = np.var(data)
std_dev_val = np.std(data)

if std_dev_val < 10:
    spread_insight = "Low variation (values stay close to the mean)."
else:
    spread_insight = "High variation (values are widely spread out)."

above_mean = data[data > mean_val]
count_above_mean = len(above_mean)

print()
print("--- Dataset Summary ---")
print(f"Values Entered  : {data}")
print(f"Total Count     : {n}")
print(f"Sum             : {total_sum:.2f}")
print(f"Mean (Average)  : {mean_val:.2f}")
print(f"Minimum         : {min_val:.2f}")
print(f"Maximum         : {max_val:.2f}")
print()
print("--- Spread & Variation Measures ---")
print(f"Variance (var)  : {variance_val:.2f}")
print(f"Std Deviation (std): {std_dev_val:.2f}")
print(f"Spread Insight  : {spread_insight}")
print()
print("--- Values Above Mean ---")
print(f"Above-Mean Values : {above_mean}")
print(f"Count Above Mean  : {count_above_mean}")
