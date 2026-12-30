# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Inorder DFS
        # T: O(h + k) => reach the left most node first
        # S: O(h)
        self.res = 0
        self.count = k

        def inorder(node: Optional[TreeNode]) -> None:
            if not node or self.count <= 0:
                return

            inorder(node.left)
            self.count-= 1
            if self.count == 0:
                self.res = node.val
                return
            inorder(node.right)

        inorder(root)
        return self.res
