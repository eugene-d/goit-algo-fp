import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def generate_colors(num_nodes):
    """Генерує градієнт кольорів від темного до світлого"""
    if num_nodes == 0:
        return []

    if num_nodes == 1:
        return ["#1296F0"]

    start_color = (44, 62, 80)    # #2C3E50 - темний
    end_color = (236, 240, 241)   # #ECF0F1 - світлий

    colors = []
    for i in range(num_nodes):
        ratio = i / (num_nodes - 1) if num_nodes > 1 else 0

        r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
        g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
        b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)

        hex_color = f"#{r:02X}{g:02X}{b:02X}"
        colors.append(hex_color)

    return colors


def dfs_preorder(root):
    if not root:
        return []

    stack = [root]
    visited_order = []

    while stack:
        node = stack.pop()
        visited_order.append(node)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return visited_order


def dfs_inorder(root):
    """Обхід у глибину: in-order (лівий → корінь → правий) з використанням стеку"""
    if not root:
        return []

    stack = []
    visited_order = []
    current = root

    while stack or current:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        visited_order.append(current)

        current = current.right

    return visited_order


def dfs_postorder(root):
    if not root:
        return []

    stack = []
    visited_order = []
    last_visited = None
    current = root

    while stack or current:
        if current:
            stack.append(current)
            current = current.left
        else:
            peek_node = stack[-1]
            if peek_node.right and last_visited != peek_node.right:
                current = peek_node.right
            else:
                visited_order.append(peek_node)
                last_visited = stack.pop()

    return visited_order


def bfs(root):
    if not root:
        return []

    queue = deque([root])
    visited_order = []

    while queue:
        node = queue.popleft()
        visited_order.append(node)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return visited_order


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Бінарне дерево"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False,
            node_size=2500, node_color=colors, font_size=12, font_weight='bold')
    plt.show()


def reset_colors(root, default_color="skyblue"):
    if not root:
        return

    stack = [root]
    while stack:
        node = stack.pop()
        node.color = default_color

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)


def get_traversal_order(root, traversal_type):
    traversal_methods = {
        'dfs_preorder': dfs_preorder,
        'dfs_inorder': dfs_inorder,
        'dfs_postorder': dfs_postorder,
        'bfs': bfs
    }

    if traversal_type not in traversal_methods:
        raise ValueError(f"Невідомий тип обходу: {traversal_type}")

    return traversal_methods[traversal_type](root)


def visualize_traversal(root, traversal_type='dfs_preorder'):
    # Скидаємо кольори до базового стану
    reset_colors(root)

    visited_order = get_traversal_order(root, traversal_type)

    if not visited_order:
        print("Дерево порожнє")
        return

    colors = generate_colors(len(visited_order))

    for i, node in enumerate(visited_order):
        node.color = colors[i]

    titles = {
        'dfs_preorder': 'DFS Pre-order (корінь → лівий → правий)',
        'dfs_inorder': 'DFS In-order (лівий → корінь → правий)',
        'dfs_postorder': 'DFS Post-order (лівий → правий → корінь)',
        'bfs': 'BFS Level-order (рівень за рівнем)'
    }

    title = titles.get(traversal_type, f'Обхід: {traversal_type}')

    draw_tree(root, title)

    visit_sequence = " → ".join([str(node.val) for node in visited_order])
    print(f"Порядок відвідування ({traversal_type}): {visit_sequence}")


def create_test_tree():
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)
    return root


if __name__ == "__main__":
    # Створення тестового дерева
    print("Створення тестового дерева...")
    root = create_test_tree()

    # Демонстрація всіх типів обходу
    traversal_types = [
        'dfs_preorder',
        'dfs_inorder',
        'dfs_postorder',
        'bfs'
    ]

    print("\nВізуалізація різних типів обходу дерева:")
    print("=" * 50)

    for traversal_type in traversal_types:
        print(f"\n{traversal_type.upper()}:")
        visualize_traversal(root, traversal_type)

    # Тестування крайніх випадків
    print("\nТестування крайніх випадків:")
    print("=" * 30)

    # Порожнє дерево
    print("\nПорожнє дерево:")
    visualize_traversal(None, 'bfs')

    # Дерево з одним вузлом
    print("\nДерево з одним вузлом:")
    single_node = Node(42)
    visualize_traversal(single_node, 'dfs_preorder')
