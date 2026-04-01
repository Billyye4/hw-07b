# HW 07b: Testing a Legacy System - Triangle Classification

## Description
This repository contains the deliverables for the "Testing a Legacy System" assignment. The objective of this project was to take an existing, buggy Python program (`Triangle.py`) that classifies triangles based on the lengths of their three sides, and develop a comprehensive test suite (`TestTriangle.py`) using Python's `unittest` framework. 

After using the test suite to expose five core logic defects in the original code, the legacy system was debugged and refactored. The final implementation successfully passes all 14 test cases, ensuring full coverage of valid equivalence classes, boundary values, and mathematical constraints (such as the Triangle Inequality Theorem).

## Files Included
* `Triangle.py`: The core classification program (now debugged and fully functional).
* `TestTriangle.py`: The `unittest` test suite containing 14 comprehensive test cases.

## How to Run the Tests
To execute the test suite and verify the logic, navigate to the repository folder in your terminal and run the following command:
`python -m unittest TestTriangle`

**Expected Output:**
All 14 tests should run successfully, returning an `OK` status with zero failures.

## Author
[Billy Ye]