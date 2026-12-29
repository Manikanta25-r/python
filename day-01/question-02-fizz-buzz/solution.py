class Solution:
    def fizzBuzz(self, n):
        """Return Fizz, Buzz, FizzBuzz, or the number as a string."""
        if n % 15 == 0:
            return "FizzBuzz"
        if n % 3 == 0:
            return "Fizz"
        if n % 5 == 0:
            return "Buzz"
        return str(n)


# Local examples (remove/comment out when submitting on GeeksforGeeks):
if __name__ == "__main__":
    solution = Solution()
    for number in (3, 5, 15, 7):
        print(solution.fizzBuzz(number))
