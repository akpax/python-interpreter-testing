"""Test speed of Python loops vs list comprehension.

The Python interpreter generates a lot of byte code to execute Python for loops,
while a list comprehension is a single byte code call that invokes the C function
directly, which results in fewer dispatches and less overhead.

This module benchmarks the performance of traditional Python for loops against
list comprehensions when performing element-wise operations on large sequences.
The test multiplies each element in a range by 2 using both approaches and
measures execution time.

Each test runs 3 iterations and reports the average execution time for processing
1,000,000 elements.
"""
import time

python_loop_times = []
for i in range(3):
    start_time = time.time()
    for j in range(1000000):
        x = j * 2
    end_time = time.time()
    python_loop_times.append(end_time - start_time)
    print(f"Time taken: {end_time - start_time} seconds")

print(f"Average time taken for python loop: {sum(python_loop_times)/3} seconds")


list_comprehension_times = []
for i in range(3):
    start_time = time.time()
    x = [j * 2 for j in range(1000000)]
    end_time = time.time()
    list_comprehension_times.append(end_time - start_time)
    print(f"Time taken: {end_time - start_time} seconds")

print(f"Average time taken for list comprehension: {sum(list_comprehension_times)/3} seconds")