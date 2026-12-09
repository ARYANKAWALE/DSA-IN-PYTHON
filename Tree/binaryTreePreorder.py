root = [1,None,2,3]
result = []
def btp(node):
    if node == None:
        return
        result.append(node.val)
        btp(node.left)
        btp(node.right)
        btp(root)
    return result