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

# Прямой обход
def forward(node):
    if node is None:
        return []
    return [node.value] + forward(node.left) + forward(node.right)

# Центральный обход
def central(node):
    if node is None:
        return []
    return central(node.left) + [node.value] + central(node.right)

# Концевой обход
def reverse(node):
    if node is None:
        return []
    return reverse(node.left) + reverse(node.right) + [node.value]


tree_str = "8(3(1,6(4,7)),10(,14(13,)))"
tree_root = transfer(tree_str)

print("Прямой обход:", forward(tree_root))
print("Центральный обход:", central(tree_root))
print("Концевой обход:", reverse(tree_root))



