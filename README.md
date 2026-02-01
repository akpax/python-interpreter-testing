# Python Performance Testing: Loops vs Native Functions vs List Comprehensions

This repository contains performance benchmarks comparing different Python approaches to common operations, demonstrating the performance benefits of using native C-implemented functions and list comprehensions over traditional Python loops.

## Python Compilation and Execution Process

Understanding how Python executes code helps explain the performance differences:

1. **Python code is converted into bytecode** by the Python compiler (part of the CPython interpreter, which is written in C)
2. **Bytecode is executed by the Python Virtual Machine (PVM)**, which is part of CPython
3. **CPython is implemented in C** and can invoke C functions directly, resulting in fewer dispatches and less overhead

### Why Bytecode Dispatch is Compute-Intensive

When Python executes bytecode, each instruction requires:

- **Instruction decoding**: The VM must interpret each bytecode instruction
- **Stack operations**: Managing the evaluation stack (pushing/popping values)
- **Name lookups**: Resolving variable and function names in namespaces
- **Type checking**: Dynamic type checking at runtime
- **Function call overhead**: Setting up call frames, argument passing, and return handling

In contrast, native C functions (like those used in list comprehensions and built-in functions) are compiled directly to machine code and executed by the CPU with minimal overhead. When using native Python functions and list comprehensions, Python invokes a single C function when converted to bytecode, as opposed to multiple Python bytecode functions that are invoked when using a Python loop.

### Notes

- C code is compiled into machine code (binary 1s and 0s) by the compiler and executed directly by the CPU
- Native Python functions (like `sum()`, `map()`, etc.) are implemented in C and bypass much of the bytecode interpretation overhead
- List comprehensions are optimized at the bytecode level to call C functions directly, making them faster than equivalent Python loops

## Test Files

### [list_comprehension.py](list_comprehension.py)

Compares Python `for` loops vs list comprehensions for element-wise operations (multiplying 1,000,000 elements by 2).

**Results**: Python loop: 0.0504s | List comprehension: 0.0281s (~1.8x faster)

### [native_python_functions.py](native_python_functions.py)

Compares manual loop summation vs built-in `sum()` function (summing 1,000,000 integers).

**Results**: Loop sum: 0.0564s | `sum()` function: 0.0092s (~6.1x faster)

### [list_comprehsnion_w_native_func.py](list_comprehsnion_w_native_func.py)

Compares list comprehensions vs `map()` function for element-wise transformations (multiplying 1,000,000 elements by 2).

**Results**: List comprehension: 0.0288s | `map()` function: 0.006s (~4.7x faster)

Compared to a transformation in a traditional for loop (0.0504s base case from `list_comprehension.py` test), `map()` is ~8.4x faster.

## Running the Tests

Each test file can be run independently:

```bash
python list_comprehension.py
python native_python_functions.py
python list_comprehsnion_w_native_func.py
```

Each test runs 3 iterations and reports both individual and average execution times for processing 1,000,000 elements.
