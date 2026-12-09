# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # DFS
        # T: O(n)
        # S: O(h)
        self.diameter = 0

        def maxDepth(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            maxLeft = maxDepth(node.left)
            maxRight = maxDepth(node.right)
            self.diameter = max(self.diameter, maxLeft + maxRight)

            return 1 + max(maxLeft, maxRight)

        maxDepth(root)
        return self.diameter
