import numpy as np
import time

# =========================================
# TASK 1: Create an Array and Basic Math
# =========================================

print("========== TASK 1 ==========")

# Create NumPy array
temps_celsius = np.array([22, 25, 28, 24, 26])

# Convert to Fahrenheit (Vectorized operation)
temps_fahrenheit = temps_celsius * 1.8 + 32

# Calculate average Fahrenheit
average_fahrenheit = np.mean(temps_fahrenheit)

# Print results
print("Celsius:", temps_celsius)
print("Fahrenheit:", temps_fahrenheit)
print("Average Fahrenheit:", round(average_fahrenheit, 1))


# =========================================
# TASK 2: Array Shape and Statistics
# =========================================

print("\n========== TASK 2 ==========")

scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

# Shape
print("Shape:", scores.shape)

# Total elements
print("Total elements:", scores.size)

# Highest score
print("Highest score:", np.max(scores))

# Lowest score
print("Lowest score:", np.min(scores))

# Range
print("Range:", np.max(scores) - np.min(scores))


# =========================================
# TASK 3: Performance Comparison
# =========================================

print("\n========== TASK 3 ==========")

# Create NumPy array
numpy_array = np.arange(1, 50001)

# Create Python list
python_list = list(range(1, 50001))

# NumPy sum timing
start_numpy = time.time()
numpy_sum = np.sum(numpy_array)
end_numpy = time.time()

# Python sum timing
start_python = time.time()
python_sum = sum(python_list)
end_python = time.time()

# Calculate time differences
numpy_time = end_numpy - start_numpy
python_time = end_python - start_python

# Calculate speed difference
speed_ratio = python_time / numpy_time if numpy_time != 0 else float("inf")

# Print results
print("NumPy sum:", numpy_sum)
print("Python sum:", python_sum)
print("NumPy time:", f"{numpy_time:.4f} seconds")
print("Python time:", f"{python_time:.4f} seconds")
print("NumPy is", round(speed_ratio, 1), "x faster")