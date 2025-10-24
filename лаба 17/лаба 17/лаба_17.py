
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
        23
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

def forward(node):
    if node is None:
        return []
    return [node.value] + forward(node.left) + forward(node.right)

def central(node):
    if node is None:
        return []
    return central(node.left) + [node.value] + central(node.right)

def reverse(node):
    if node is None:
        return []
    return reverse(node.left) + reverse(node.right) + [node.value]

def add_node(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = add_node(root.left, value)
    elif value > root.value:
        root.right = add_node(root.right, value)
    return root

def delete_node(root, value):
    if root is None:
        return root
    if value < root.value:
        root.left = delete_node(root.left, value)
    elif value > root.value:
        root.right = delete_node(root.right, value)
    else:
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        min_larger_node = get_min(root.right)
        root.value = min_larger_node.value
        root.right = delete_node(root.right, root.value)
    return root

def get_min(node):
    while node.left:
        node = node.left
    return node

def search(root, value):
    if root is None or root.value == value:
        return root
    if value < root.value:
        return search(root.left, value)
    return search(root.right, value)

def print_tree(node):
    if node is None:
        return ""
    result = str(node.value)
    if node.left or node.right:
        result += f"({print_tree(node.left)},{print_tree(node.right)})"
    return result

def menu():
    tree_str = input("Введите дерево в линейно-скобочной записи: ")
    tree_root = transfer(tree_str)
    
    while True:
        print("\nМеню:")
        print("1. Добавить вершину")
        print("2. Удалить вершину")
        print("3. Найти вершину")
        print("4. Печать дерева")
        print("5. Выход")
        
        choice = input("Выберите операцию: ")
        
        if choice == "1":
            value = int(input("Введите значение для добавления: "))
            tree_root = add_node(tree_root, value)
        
        elif choice == "2":
            value = int(input("Введите значение для удаления: "))
            tree_root = delete_node(tree_root, value)
        
        elif choice == "3":
            value = int(input("Введите значение для поиска: "))
            node = search(tree_root, value)
            if node:
                print(f"Вершина {value} найдена.")
            else:
                print(f"Вершина {value} не найдена.")
        
        elif choice == "4":
            print("Дерево:", print_tree(tree_root))
        
        elif choice == "5":
            print("Выход из программы.")
            break

        else:
            print("Некорректный выбор. Попробуйте снова.")

# Вызов меню
menu()

