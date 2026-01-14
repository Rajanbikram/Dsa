class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxPathSum(self, root: TreeNode) -> int:
        max_sum = float('-inf')
        
        def recurse(node):
            nonlocal max_sum
            if not node:
                return 0
            left = max(0, recurse(node.left))
            right = max(0, recurse(node.right))
            path = node.val + left + right
            max_sum = max(max_sum, path)
            return node.val + max(left, right)
        
        if root:
            recurse(root)
        return max_sum if max_sum != float('-inf') else 0