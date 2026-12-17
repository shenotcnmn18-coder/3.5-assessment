# File: canomon_tree_dfs.py
# Assessment 3.5: DFS Method in Tree (PreOrder, InOrder, PostOrder)
# Name Input: SHANE CANOMON -> SHANECANOMON

from collections import deque


class Node:
    """Represents a single node in a binary tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_complete_binary_tree(characters):
    """Builds a complete binary tree level-by-level from a list of characters."""
    if not characters:
        return None

    root = Node(characters[0])
    queue = deque([root])
    index = 1

    while index < len(characters):
        current = queue.popleft()

        if index < len(characters):
            current.left = Node(characters[index])
            queue.append(current.left)
            index += 1

        if index < len(characters):
            current.right = Node(characters[index])
            queue.append(current.right)
            index += 1

    return root


def preorder_dfs(node):
    """PreOrder traversal: Root -> Left -> Right."""
    if node is None:
        return []
    return [node.value] + preorder_dfs(node.left) + preorder_dfs(node.right)


def inorder_dfs(node):
    """InOrder traversal: Left -> Root -> Right."""
    if node is None:
        return []
    return inorder_dfs(node.left) + [node.value] + inorder_dfs(node.right)


def postorder_dfs(node):
    """PostOrder traversal: Left -> Right -> Root."""
    if node is None:
        return []
    return postorder_dfs(node.left) + postorder_dfs(node.right) + [node.value]


def main():
    student_name = "SHANE CANOMON"
    letters = list(student_name.replace(" ", ""))

    root = build_complete_binary_tree(letters)

    pre_result = preorder_dfs(root)
    in_result = inorder_dfs(root)
    post_result = postorder_dfs(root)

    print("Assessment 3.5: DFS Method in Tree")
    print(f"Name      : {student_name}")
    print(f"Characters: {' '.join(letters)}")
    print("-" * 50)
    print(f"PreOrder  : {' - '.join(pre_result)}")
    print(f"InOrder   : {' - '.join(in_result)}")
    print(f"PostOrder : {' - '.join(post_result)}")


if __name__ == "__main__":
    main()