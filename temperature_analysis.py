import numpy as np
import time
#Task1 Create an Array and Basic Math
#1.Create a NumPy array called temps_celsius with these values
temps_celsius = np.array([22, 25, 28, 24, 26])
#2.Convert all temperatures to Fahrenheit using: F = C × 1.8 + 32
fahrenheit_temp = temps_celsius*1.8 + 32
#3.Print both Celsius and Fahrenheit arrays
print(f"Celsius: {temps_celsius}")
print(f"Fahrenheit: {fahrenheit_temp}")
#4.Calculate the average temperature in Fahrenheit
average_fahrenheit = np.mean(fahrenheit_temp)
print(f"Average Fahrenheit: {average_fahrenheit}")

#Task2 Array Shape and Statistics
test_scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
#1.Print the shape of this array
print(f"Shape: {test_scores.shape}")
#2.Find the total number of elements in the array
print(f"Total elements: {len(test_scores)}")
#3.Calculate the highest score
max_high = test_scores.max()
print(f"Highest score: {max_high}")
#4.Calculate the lowest score
min_low = test_scores.min()
print(f"Lowest scores: {min_low}")
#5.Calculate the range (difference between highest and lowest)
range_of = max_high - min_low
print(f"Range: {range_of}")

#Task 3 Performance Comparison
#1.Create a NumPy array with numbers from 1 to 50000 using np.arange(1, 50001)
# 1. Create a NumPy array with numbers from 1 to 50,000
# We use np.arange (not np.array) to create a range of numbers
numpy_numbers = np.arange(1, 50001)

# 2. Create a Python list with the same numbers
# Make sure you haven't used "range" as a variable name earlier!
python_numbers = list(range(1, 50001))

# 3 & 5. Measure how long NumPy takes to sum the numbers
start_np = time.time()
numpy_sum = np.sum(numpy_numbers)
end_np = time.time()
numpy_time = end_np - start_np

# 4 & 5. Measure how long Python takes to sum the numbers
start_py = time.time()
python_sum = sum(python_numbers)
end_py = time.time()
python_time = end_py - start_py

# 6. Calculate how many times faster NumPy is
speed_factor = python_time / numpy_time

# --- DISPLAY THE RESULTS ---

print(f"NumPy sum: {numpy_sum}")
print(f"Python sum: {python_sum}")

# :.4f rounds the number to 4 decimal places
print(f"NumPy time: {numpy_time:.4f} seconds")
print(f"Python time: {python_time:.4f} seconds")

# :.1f rounds the speed factor to 1 decimal place
print(f"NumPy is {speed_factor:.1f}x faster") 