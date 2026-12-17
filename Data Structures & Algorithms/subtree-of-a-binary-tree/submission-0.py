# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        # An empty subtree exists in any tree
        if subRoot is None:
            return True

        # Main tree is empty, but subRoot is not
        if root is None:
            return False

        # Check if the current tree matches subRoot
        if self.isSameTree(root, subRoot):
            return True

        # Search in the left and right subtrees
        left_check = self.isSubtree(root.left, subRoot)
        right_check = self.isSubtree(root.right, subRoot)
        return left_check or right_check

    def isSameTree(self, p, q):
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val != q.val:
            return False
        left_check = self.isSameTree(p.left, q.left)
        right_check = self.isSameTree(p.right, q.right)

        return left_check and right_check
