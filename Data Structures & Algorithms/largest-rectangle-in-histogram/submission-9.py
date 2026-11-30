class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Stack
        # T: O(n)
        # S: O(n)
        stack = []
        heights.append(0)
        maxArea = 0

        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                currH = heights[stack.pop()]
                currW = (i - stack[-1] - 1) if stack else i
                maxArea = max(maxArea, currH * currW)
            stack.append(i)
        return maxArea
