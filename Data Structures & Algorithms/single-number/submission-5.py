class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # T: O(n)
        # S: O(1)
        res = 0

        for num in nums:
            res ^= num # x ^ 0 = x, x ^ x = 0

        return res
        