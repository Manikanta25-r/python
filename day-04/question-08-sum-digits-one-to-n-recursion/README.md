# Question 8: Sum of Digits from 1 to N Using Recursion

- **Workbook topic:** Functions
- **Difficulty:** Easy
- **Company listed in the workbook:** Freshers
- **Source:** [GeeksforGeeks practice problem](https://www.geeksforgeeks.org/problems/compute-sum-of-digits-in-all-numbers-from-1-to-n2855/1)

## Problem

Given an integer n, find the total of the digits of every number from 1 through n.

For example, when n = 12, the calculation is:

`1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + (1 + 0) + (1 + 1) + (1 + 2) = 51`

## Beginner-friendly explanation

A direct loop through every number would be too slow for the problem's large input limit. Instead, we use a mathematical pattern and recursion.

1. **Base case:** If n is a single digit, the answer is `1 + 2 + ... + n`, which is `n * (n + 1) // 2`.
2. Find the first digit of n and the place value it occupies. For 328, the first digit is 3 and the place value is 100.
3. Split n into the first digit and the remaining part. For 328, the remaining part is 28.
4. Add the contribution from all complete groups of smaller numbers and from the repeated first digit.
5. Recursively calculate the answer for the remaining part.

The recursion removes one leading digit each time, so it eventually reaches the single-digit base case.

## Examples

| Input | Output |
|---:|---:|
| 5 | 15 |
| 12 | 51 |
| 328 | 3241 |

## Complexity

- **Time:** O(log n), because each recursive call removes one digit.
- **Auxiliary space:** O(log n), for the recursion call stack.

## Run

```bash
python solution.py
```
