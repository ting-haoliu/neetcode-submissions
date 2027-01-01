class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # Math
        # T: O(n)
        # S: O(1)
        n = len(nums)

        expectedSum = n * (n + 1) // 2
        actualSum = sum(nums)

        return expectedSum - actualSum
