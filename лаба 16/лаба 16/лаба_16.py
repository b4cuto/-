class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def transfer(s: str) -> Node:

    def helper(index):
        if index >= len(s):
            return None, index

        if s[index] in "(),":
            return None, index

        start = index
        while index < len(s) and (s[index].isdigit() or s[index] == '-'):
            index += 1
        node = Node(int(s[start:index]))

        if index < len(s) and s[index] == '(':
            index += 1
            node.left, index = helper(index)
            if index < len(s) and s[index] == ',':
                index += 1
                node.right, index = helper(index)
            if index < len(s) and s[index] == ')':
                index += 1

        return node, index

    root, _ = helper(0)
    return root

def forward_non_recursive(node):
    if node is None:
        return ""
    
    stack = [node]
    result = []
    
    while stack:
        current = stack.pop()
        result.append(str(current.value))
        
        if current.right:
            stack.append(current.right)
        
        if current.left:
            stack.append(current.left)
    
    return " ".join(result)

tree_str = "8(3(1,6(4,7)),10(,14(13,)))"
tree_root = transfer(tree_str)

print("Не рекурсивный прямой обход:", forward_non_recursive(tree_root))


