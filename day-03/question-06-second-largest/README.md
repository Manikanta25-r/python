# Second Largest Element

## Problem
Given an array of positive integers, return the second largest **distinct** element. If there is no second largest distinct element, return `-1`.

## Examples
- `[12, 35, 1, 10, 34, 1]` → `34`
- `[10, 5, 10]` → `5`
- `[10, 10, 10]` → `-1`

## Approach
1. Start with `largest` and `second_largest` set to `None`.
2. Visit each number once.
3. If the number is greater than the largest, move the old largest into second place and update the largest.
4. Otherwise, if it is different from the largest and greater than the current second largest, update the second largest.
5. If no second largest value was found, return `-1`.

The solution does not sort or change the original array.

## Complexity
- Time: **O(n)** — the array is visited once.
- Auxiliary space: **O(1)** — only two tracking variables are used.

## Run
```bash
python solution.py
```
