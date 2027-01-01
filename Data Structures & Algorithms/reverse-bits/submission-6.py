class Solution:
    def reverseBits(self, n: int) -> int:
        # Bit Manipulation
        # T: O(1) => O(32)
        # S: O(1)
        res = 0

        for _ in range(32):
            res = (res << 1) | (n & 1)
            n >>= 1
        return res
