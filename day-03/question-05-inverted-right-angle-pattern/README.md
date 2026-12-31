# Pattern 5 – Inverted Right-Angle Triangle

## Problem
Given a number `n`, print an inverted right-angle triangle using asterisks (`*`). The first row contains `n` stars, and each following row contains one fewer star.

## Example
For `n = 5`, the output is:

```text
*****
****
***
**
*
```

## Approach
1. Start the outer loop at `n` and count down to 1.
2. For each row, use an inner loop to print that row's number of stars.
3. Print a newline after each row.

## Complexity
- Time: **O(n²)** — the total number of stars printed is n + (n-1) + ... + 1.
- Auxiliary space: **O(1)** — only loop variables are used.

## Run
```bash
python solution.py
```
