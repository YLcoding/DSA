# Implement Quick Sort

## Problem Description
Implement the Quick Sort algorithm to sort an array of integers in ascending order.

## Input Format
- A single line containing space-separated integers
- Example: `5 3 8 1 9 2`

## Output Format
- A single line containing the sorted integers separated by spaces
- Example: `1 2 3 5 8 9`

## Test Cases

### Test Case 1
- **Input**: `5 3 8 1 9 2`
- **Expected Output**: `1 2 3 5 8 9`

### Test Case 2
- **Input**: `10 7 3 15 2 8 1`
- **Expected Output**: `1 2 3 7 8 10 15`

### Test Case 3
- **Input**: `1`
- **Expected Output**: `1`

## Solution
The solution implements Quick Sort using a divide-and-conquer approach:
1. Choose a pivot element (middle element)
2. Partition the array into elements less than, equal to, and greater than the pivot
3. Recursively sort the left and right partitions
4. Combine the sorted partitions

## Algorithm Complexity
- **Time Complexity**: O(n log n) average case, O(n²) worst case
- **Space Complexity**: O(log n) average case due to recursion stack

## Running the Solution
```bash
python -m src.dsa_project.cli test "implement quick sort" "quick_sort_solution"
```
