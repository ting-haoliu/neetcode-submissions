class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Set
        # T: O(n + m)
        # S: O(min(n, m))
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        seen = set(nums1)
        res = []

        for num in nums2:
            if num in seen:
                res.append(num)
                seen.remove(num)
        return res
