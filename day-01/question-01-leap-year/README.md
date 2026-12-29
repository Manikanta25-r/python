# 1. Leap Year

- **Topic:** Loops
- **Difficulty:** Easy
- **Companies in workbook:** Zoho
- **Platform:** GeeksforGeeks
- **Practice link:** https://www.geeksforgeeks.org/problems/leap-year0943/1

## Problem summary

Given a year, determine whether it is a leap year. The GeeksforGeeks judge version uses the integer result `1` for a leap year and `0` otherwise.

## Logic

A year is a leap year when either:
1. It is divisible by 400; or
2. It is divisible by 4 but not by 100.

The modulo operator (`%`) checks divisibility: a remainder of zero means the year is exactly divisible.

## Python solution

See [solution.py](solution.py).

```python
class Solution:
    def isLeap(self, N):
        return int(N % 400 == 0 or (N % 4 == 0 and N % 100 != 0))
```

## Walk-through

For `N = 1900`, the year is divisible by 100 but not by 400, so it is not a leap year and the function returns `0`.

For `N = 2000`, the year is divisible by 400, so the function returns `1`.

For `N = 2024`, it is divisible by 4 and not by 100, so the function returns `1`.

## Complexity

- **Time:** O(1) — a fixed number of modulo and boolean operations.
- **Auxiliary space:** O(1).

## Test cases

| Year | Expected |
|---:|---:|
| 4 | 1 |
| 2021 | 0 |
| 1900 | 0 |
| 2000 | 1 |
| 2024 | 1 |

The local examples in `solution.py` were run successfully. Use the exact method signature expected by the GeeksforGeeks Python editor if its template differs.
