# Question 7: Remove Duplicates from Sorted Array

- **Workbook topic:** List & Arrays
- **Difficulty:** Easy
- **Companies listed in the workbook:** Zoho, Microsoft, Google, Wipro
- **Source:** [GeeksforGeeks practice problem](https://www.geeksforgeeks.org/problems/remove-duplicate-elements-from-sorted-array/1?itm_source=geeksforgeeks&itm_medium=article&itm_campaign=practice_card&selectedLang=python3)

## Problem

Given a sorted list, remove repeated values so that each value appears only once. Return the list of distinct values in the same order.

## Beginner-friendly approach: two pointers

1. If the list has zero or one element, it already has no duplicates.
2. Keep `next_position = 1`. This is where the next new value should be stored.
3. Read the list from the second element onward.
4. If the current value is different from the value just before it, copy it to `next_position` and move `next_position forward.
5. Delete everything after the last distinct value and return the shortened list.

Because the list is sorted, equal values are next to each other. We only need to compare neighboring values.

## Example

Input: `[1, 2, 2, 3, 4, 4, 4, 5, 5]`

The distinct values are `[1, 2, 3, 4, 5]`.

Output: `[1, 2, 3, 4, 5]`

## Complexity

- **Time:** O(n), where n is the number of elements. We scan the list once.
- **Auxiliary space:** O(1). The existing list is updated in place.

## Run

```bash
python solution.py
```
