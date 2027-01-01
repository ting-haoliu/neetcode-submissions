class Solution:
    def countBits(self, n: int) -> List[int]:
        # Bit Manipulation (DP)
        # T: O(n)
        # S: O(1)
        """
        0 -> 0000
        1 -> 0001
        2 -> 0010
        3 -> 0011
        4 -> 0100
        5 -> 0101
        6 -> 0110
        7 -> 0111
        8 -> 1000
        """
        res = [0] * (n + 1)

        for i in range(1, n + 1):
            res[i] = res[i >> 1] + (i & 1)
        return res
        