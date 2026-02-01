"""Test speed of list comprehension vs native Python functions.

This module benchmarks the performance of list comprehension against native
Python functions (specifically map) when performing element-wise operations
on large sequences. The test multiplies each element in a range by 2 using
both approaches and measures execution time.

The Python interpreter generates a lot of byte code to execute Python for loops,
while a list comprehension is a single byte code call that invokes the C function
directly, which results in fewer dispatches and less overhead. This test
demonstrates the performance difference between these approaches.

Each test runs 3 iterations and reports the average execution time for processing
1,000,000 elements.
"""
import time


# Test 1: List comprehension - multiplying each element by 2
list_comprehension_times = []
for i in range(3):
    start_time = time.time()
    x = [j * 2 for j in range(1000000)]
    end_time = time.time()
    list_comprehension_times.append(end_time - start_time)
    print(f"Time taken: {end_time - start_time} seconds")

print(f"Average time taken for list comprehension: {sum(list_comprehension_times)/3} seconds")


# Test 2: Map function called directly - creates list containing single map object
map_function_times = []
for i in range(3):
    start_time = time.time()
    x = [map(lambda x: x * 2, range(1000000))]
    end_time = time.time()
    map_function_times.append(end_time - start_time)
    print(f"Time taken: {end_time - start_time} seconds")

print(f"Average time taken for map function call: {sum(map_function_times)/3} seconds")