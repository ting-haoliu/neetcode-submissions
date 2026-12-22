from collections import deque

class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        # T: O(log n)
        # S: O(log n)
        res = deque()

        while columnNumber:
            columnNumber -= 1
            remainder = columnNumber % 26
            res.appendleft(chr(ord('A') + remainder))
            columnNumber //= 26
        return "".join(res)
