# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # DFS
        # T: O(n)
        # S: O(n)
        def isBST(node: Optional[Tree], minVal: int, maxVal: int) -> bool:
            if not node:
                return True

            if not (minVal < node.val < maxVal):
                return False

            return (isBST(node.left, minVal, node.val) and
                    isBST(node.right, node.val, maxVal))

        return isBST(root, float('-inf'), float('inf'))
