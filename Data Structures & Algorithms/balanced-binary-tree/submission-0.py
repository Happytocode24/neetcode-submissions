# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def dfs(node):

            if node is None:
                return 0

            left_height = dfs(node.left)

            # If left subtree is unbalanced
            if left_height == -1:
                return -1

            right_height = dfs(node.right)

            # If right subtree is unbalanced
            if right_height == -1:
                return -1

            # Check height difference
            if abs(left_height - right_height) > 1:
                return -1

            # Return height of current node
            return 1 + max(left_height, right_height)

        return dfs(root) != -1
