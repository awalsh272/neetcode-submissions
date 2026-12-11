# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        traversal_list = []
        q = deque()
        if root:
            q.append(root)
            traversal_list.append([root.val])

        while q:
            sublist = []
            for i in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                    sublist.append(node.left.val)
                if node.right:
                    q.append(node.right)
                    sublist.append(node.right.val)
                    
            if sublist:  
                traversal_list.append(sublist)

        return traversal_list
                

        