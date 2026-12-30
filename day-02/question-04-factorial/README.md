# Factorial

## Problem
Calculate the factorial of a non-negative integer.

The factorial of `n` is the product of all positive integers from 1 to `n`. By definition, `0! = 1`.

## Approach
1. Start with `result = 1`.
2. Loop from 1 through `n`.
3. Multiply `result` by the current number in each iteration.
4. Return the final result.

## Examples
- Input: `5` → Output: `120`
- Input: `4` → Output: `24`
- Input: `0` → Output: `1`

## Complexity
- Time: **O(n)** — the loop runs n times.
- Auxiliary space: **O(1)** — only one result variable is used.

## Run
```bash
python solution.py
```
