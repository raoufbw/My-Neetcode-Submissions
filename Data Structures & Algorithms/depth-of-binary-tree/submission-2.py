# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        res = []

        q = deque()
        q.append(root)

        while q:
            n = len(q)
            temp = []
            
            for _ in range(n):
                node = q.popleft()

                if node:
                    temp.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            
            if temp:
                res.append(temp)

        return len(res)