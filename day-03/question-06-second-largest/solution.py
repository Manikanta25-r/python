class Solution:
    def getSecondLargest(self, arr):
        largest = None
        second_largest = None

        for number in arr:
            if largest is None or number > largest:
                second_largest = largest
                largest = number
            elif number != largest and (second_largest is None or number > second_largest):
                second_largest = number

        if second_largest is None:
            return -1

        return second_largest


if __name__ == "__main__":
    solution = Solution()
    print(solution.getSecondLargest([12, 35, 1, 10, 34, 1]))  # 34
    print(solution.getSecondLargest([10, 5, 10]))             # 5
    print(solution.getSecondLargest([10, 10, 10]))            # -1
