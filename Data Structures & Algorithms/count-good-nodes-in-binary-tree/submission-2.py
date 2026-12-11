# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    

    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        # if root:
        #     count += 1

        def dfs(root: TreeNode, path_max: int):
            nonlocal count
            if root is None:
                return None

            if root.val >= path_max:
                count += 1
                path_max = max(path_max, root.val)

            if root.left:
                # if root.left.val >= path_max:
                #     count += 1
                #     path_max = max(path_max, root.left.val)
                
                
                dfs(root.left, path_max)

            if root.right:
                # if root.right.val >= path_max:
                #     count += 1
                #     path_max = max(path_max, root.right.val)

                dfs(root.right, path_max)


        dfs(root, root.val)

        return count
            



        