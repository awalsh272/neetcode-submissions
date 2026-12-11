# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def dfs(root: TreeNode, path_max: int):
            nonlocal count
            if root is None:
                return None

            if root.val >= path_max:
                count += 1
                path_max = max(path_max, root.val)

            dfs(root.left, path_max)
            dfs(root.right, path_max)

        dfs(root, root.val)

        return count
            



        