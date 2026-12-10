# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # DFS
        # T: O(n)
        # S: O(h)
        def check_height(node: Optional[TreeNode]) -> tuple[bool, int]:
            if not node:
                return (True, 0)

            # Return early if one subtree is already unbalanced 
            left = check_height(node.left)
            if not left[0]:
                return (False, 0)

            right = check_height(node.right)
            if not right[0]:
                return (False, 0)

            is_balanced = (left[0] and right[0] and
                        abs(left[1] - right[1]) <= 1)

            return (is_balanced, 1 + max(left[1], right[1]))
        
        return check_height(root)[0]
