"""Test speed of Python loops vs native Python functions.

The Python interpreter generates a lot of byte code to execute Python for loops,
while native Python functions like sum() are implemented in C and invoked directly,
which results in fewer dispatches and less overhead.
"""
import time

loop_sum_times = []
for i in range(3):
    start_time = time.time()
    total = 0
    for j in range(1000000):
        total += j
    end_time = time.time()
    loop_sum_times.append(end_time - start_time)
    print(f"Time taken: {end_time - start_time} seconds")

print(f"Average time taken for loop sum function: {sum(loop_sum_times)/3} seconds")

native_python_functions_times = []
for i in range(3):
    start_time = time.time()
    sum(range(1000000))
    end_time = time.time()
    native_python_functions_times.append(end_time - start_time)
    print(f"Time taken: {end_time - start_time} seconds")

print(f"Average time taken for sum function (C implementation): {sum(native_python_functions_times)/3} seconds")
