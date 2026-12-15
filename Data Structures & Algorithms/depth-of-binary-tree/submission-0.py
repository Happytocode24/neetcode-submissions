# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        def dfs(root,count):
            if root is None:
                return count
            count=count+1
            left_count=dfs(root.left,count)
            right_count=dfs(root.right,count)
            return max(left_count,right_count)

        return dfs(root,0)