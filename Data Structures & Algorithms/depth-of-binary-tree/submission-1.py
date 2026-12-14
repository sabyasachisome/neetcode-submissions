# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # if root is None:
        #     return 0
        
        # max_left= self.maxDepth(root.left)
        # max_right= self.maxDepth(root.right)
        # max_height= 1+max(max_left, max_right)
        # return max_height
        if not root:
            return 0
        return 1+ max(self.maxDepth(root.left), self.maxDepth(root.right))
        