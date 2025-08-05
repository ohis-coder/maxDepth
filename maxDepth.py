class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
    
    def __repr__(self):
        return f'Node: {self.val}'
    
    def maxDepth(self, root):
        if root is None:
            return 0
        
        
        leftSubtree = self.maxDepth(root.left)
        rightSubtree = self.maxDepth(root.right)

        return 1 + max(leftSubtree, rightSubtree)
    
        


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print(root.maxDepth(root))