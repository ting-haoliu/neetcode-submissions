class Solution:
    def hammingWeight(self, n: int) -> int:
        # Bit Manipulation
        # T: O(1) => O(k), k is number of 1
        # S: O(1)
        count = 0

        while n:
            n &= (n - 1)
            count += 1

        return count
        