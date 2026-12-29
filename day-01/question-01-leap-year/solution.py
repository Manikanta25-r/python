class Solution:
    def isLeap(self, N):
        """Return 1 if N is a leap year, otherwise return 0."""
        return int(N % 400 == 0 or (N % 4 == 0 and N % 100 != 0))


# Local examples (remove/comment out when submitting on GeeksforGeeks):
if __name__ == "__main__":
    solution = Solution()
    for year in (4, 2021, 1900, 2000):
        print(year, solution.isLeap(year))
