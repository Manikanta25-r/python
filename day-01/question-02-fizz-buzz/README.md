# 2. Fizz Buzz Program

- **Topic:** Loops
- **Difficulty:** Easy
- **Companies in workbook:** Freshers
- **Platform:** GeeksforGeeks
- **Practice link:** https://www.geeksforgeeks.org/problems/the-fizzbuzz-program/1

## Problem summary

Given an integer `n`, return:
- `"Fizz"` if it is divisible by 3;
- `"Buzz"` if it is divisible by 5;
- `"FizzBuzz"` if it is divisible by both 3 and 5;
- otherwise, the number represented as a string.

## Logic

Check divisibility by both 3 and 5 first. This order matters: if we check only divisibility by 3 first, a number such as 15 would return `"Fizz"` and never reach the combined case.

Since a number divisible by both 3 and 5 is divisible by 15, `n % 15 == 0` handles the combined case.

## Python solution

See [solution.py](solution.py).

```python
class Solution:
    def fizzBuzz(self, n):
        if n % 15 == 0:
            return "FizzBuzz"
        if n % 3 == 0:
            return "Fizz"
        if n % 5 == 0:
            return "Buzz"
        return str(n)
```

## Walk-through

- `n = 3`: divisible by 3 only, so return `"Fizz"`.
- `n = 5`: divisible by 5 only, so return `"Buzz"`.
- `n = 15`: divisible by both, so return `"FizzBuzz"`.
- `n = 7`: divisible by neither, so return `"7"`.

## Complexity

- **Time:** O(1) — a fixed number of divisibility checks.
- **Auxiliary space:** O(1).

## Test cases

| Input | Expected |
|---:|---|
| 3 | Fizz |
| 5 | Buzz |
| 15 | FizzBuzz |
| 7 | 7 |

The local examples in `solution.py` were run successfully. Use the exact method signature expected by the GeeksforGeeks Python editor if its template differs.
