# Greatest of Three Numbers

## Problem
Given three numbers, return the greatest number.

## Approach
1. Compare the first number with the other two.
2. If it is greater than or equal to both, return it.
3. Otherwise, compare the second number with the other two.
4. If it is greater than or equal to both, return it.
5. If neither of those conditions is true, the third number is the greatest.

## Example
- Input: `10, 3, 2`
- Output: `10`

The solution also handles negative numbers and equal values.

## Complexity
- Time: **O(1)** — only a fixed number of comparisons.
- Auxiliary space: **O(1)** — no extra data structure is used.

## Run
```bash
python solution.py
```
