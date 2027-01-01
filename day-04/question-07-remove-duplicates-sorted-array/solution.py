class Solution:
    def removeDuplicates(self, arr):
        if len(arr) <= 1:
            return arr

        next_position = 1

        for current_position in range(1, len(arr)):
            if arr[current_position] != arr[current_position - 1]:
                arr[next_position] = arr[current_position]
                next_position += 1

        # Keep only the distinct values in the list.
        del arr[next_position:]
        return arr


if __name__ == "__main__":
    solution = Solution()

    numbers = [1, 2, 2, 3, 4, 4, 4, 5, 5]
    print(solution.removeDuplicates(numbers))  # [1, 2, 3, 4, 5]

    numbers = [2, 2, 2, 2]
    print(solution.removeDuplicates(numbers))  # [2]

    numbers = [1, 2, 3]
    print(solution.removeDuplicates(numbers))  # [1, 2, 3]
