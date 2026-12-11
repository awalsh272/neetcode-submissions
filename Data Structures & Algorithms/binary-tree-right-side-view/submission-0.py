# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        right_view = []
        q = deque()

        if root:
            q.append(root)
            right_view.append(root.val)

        while q:
            right_view_added = False
            for i in range(len(q)):
                node = q.popleft()
                if node.right:
                    q.append(node.right)
                    if not right_view_added:
                        right_view.append(node.right.val)
                        right_view_added = True
                    if node.left:
                        q.append(node.left)
                        
                if node.left and not node.right:
                    q.append(node.left)
                    if not right_view_added:
                        right_view.append(node.left.val)
                        right_view_added = True

            
        return right_view
                

        