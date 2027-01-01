class Solution:
    def sumOfDigits(self, n):
        # Find the number of digits once, before starting the recursion.
        digits = len(str(n))
        place = 10 ** (digits - 1)

        return self._sum_digits(n, place, digits - 1)

    def _sum_digits(self, n, place, digit_count):
        # Base case: for a one-digit number, the answer is 1 + 2 + ... + n.
        if n < 10:
            return n * (n + 1) // 2

        first_digit = n // place
        remaining_number = n % place

        # Sum of digits in all numbers from 1 to place - 1.
        smaller_range_sum = 45 * digit_count * (place // 10)

        # Count the contribution of the first digit and recurse on the remainder.
        return (
            first_digit * smaller_range_sum
            + (first_digit * (first_digit - 1) // 2) * place
            + first_digit * (remaining_number + 1)
            + self._sum_digits(remaining_number, place // 10, digit_count - 1)
        )


if __name__ == "__main__":
    solution = Solution()
    print(solution.sumOfDigits(5))    # 15
    print(solution.sumOfDigits(12))   # 51
    print(solution.sumOfDigits(328))  # 3241
