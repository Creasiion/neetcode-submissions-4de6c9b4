# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        '''
        Do preorder traversal DFS way
        Check root/currNode. If the node doesn't exist, that means we're at the end, so we could just return True. Before traversing, check values of left and right node IF they exist. 
        If they don't exist, that's fine
        If they do exist check:
        - If root > left -> traverse here
        - If root < right -> traverse here
        If we don't go through these if-statements, that means it isn't valid, so we return false
        - We will assume that if it's == root, that's still false, since the problem never mentioned equal to
        '''
        def dfs(node, lower, upper):
            if not node:
                return True
            if not lower < node.val < upper:
                return False
            left = dfs(node.left, lower, node.val)
            right = dfs(node.right, node.val, upper)

            return left and right
        return dfs(root, float('-inf'), float('inf'))