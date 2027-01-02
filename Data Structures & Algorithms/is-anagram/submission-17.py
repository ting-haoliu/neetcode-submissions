class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # T: O(n)
        # S: O(26) => O(1)
        if len(s) != len(t):
            return False

        count = [0] * 26

        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

        for num in count:
            if num != 0:
                return False
        return True
        