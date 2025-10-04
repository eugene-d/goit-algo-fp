import heapq
from typing import Dict, List, Tuple, Optional, Set
from collections import defaultdict

class Graph:
    """Представлення зваженого графа через список суміжності"""

    def __init__(self) -> None:
        self.vertices: Dict[str, List[Tuple[str, int]]] = defaultdict(list)

    def add_edge(self, from_vertex: str, to_vertex: str, weight: int) -> None:
        self.vertices[from_vertex].append((to_vertex, weight))

    def add_edges_from_dict(self, graph_dict: Dict[str, List[Tuple[str, int]]]) -> None:
        for vertex, edges in graph_dict.items():
            for neighbor, weight in edges:
                self.add_edge(vertex, neighbor, weight)

    def get_vertices(self) -> Set[str]:
        vertices = set(self.vertices.keys())
        for neighbors in self.vertices.values():
            for neighbor, _ in neighbors:
                vertices.add(neighbor)
        return vertices


def dijkstra(graph: Graph, start_vertex: str) -> Tuple[Dict[str, int], Dict[str, Optional[str]]]:
    """
    Алгоритм Дейкстри для знаходження найкоротших шляхів з бінарною купою.

    Алгоритм використовує мін-купу для ефективного вибору вершини з найменшою відстанню.

    Args:
        graph: граф для пошуку
        start_vertex: початкова вершина

    Returns:
        Tuple[distances, previous]:
        - distances: словник найкоротших відстаней до всіх вершин
        - previous: словник попередніх вершин для відновлення шляхів
    """
    distances: Dict[str, int] = {}
    previous: Dict[str, Optional[str]] = {}

    all_vertices = graph.get_vertices()

    for vertex in all_vertices:
        distances[vertex] = float('inf')
        previous[vertex] = None

    distances[start_vertex] = 0

    heap: List[Tuple[int, str]] = [(0, start_vertex)]
    visited: Set[str] = set()

    while heap:
        current_distance, current_vertex = heapq.heappop(heap)

        # Пропускаємо, якщо вершину вже обробили
        if current_vertex in visited:
            continue

        visited.add(current_vertex)

        for neighbor, weight in graph.vertices[current_vertex]:
            if neighbor in visited:
                continue

            new_distance = current_distance + weight

            # Якщо знайшли коротший шлях
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_vertex
                heapq.heappush(heap, (new_distance, neighbor))

    return distances, previous


def reconstruct_path(previous: Dict[str, Optional[str]], start: str, end: str) -> List[str]:
    """
    Відновлює найкоротший шлях між двома вершинами.

    Args:
        previous: словник попередніх вершин з алгоритму Дейкстри
        start: початкова вершина
        end: кінцева вершина

    Returns:
        Список вершин, що складають найкоротший шлях
    """
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    # Перевіряємо, чи існує шлях
    if path[0] != start:
        return []

    return path


def print_results(distances: Dict[str, int], previous: Dict[str, Optional[str]], start: str) -> None:
    print(f"\nНайкоротші відстані від вершини '{start}':")
    print("-" * 40)

    for vertex in sorted(distances.keys()):
        distance = distances[vertex]
        if distance == float('inf'):
            print(f"До {vertex}: недосяжна")
        else:
            path = reconstruct_path(previous, start, vertex)
            path_str = " -> ".join(path) if path else "немає шляху"
            print(f"До {vertex}: відстань = {distance}, шлях = {path_str}")


def demo_algorithm():
    print("=" * 60)
    print("ДЕМОНСТРАЦІЯ АЛГОРИТМУ ДЕЙКСТРИ З БІНАРНОЮ КУПОЮ")
    print("=" * 60)

    example_graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('D', 8), ('E', 10)],
        'D': [('E', 2)],
        'E': []
    }

    print("\nГраф для демонстрації:")
    for vertex, edges in example_graph.items():
        edges_str = ", ".join([f"{neighbor}({weight})" for neighbor, weight in edges])
        print(f"{vertex}: {edges_str if edges else 'немає виходящих ребер'}")

    graph = Graph()
    graph.add_edges_from_dict(example_graph)

    start_vertex = 'A'
    distances, previous = dijkstra(graph, start_vertex)

    print_results(distances, previous, start_vertex)

    expected = {'A': 0, 'B': 4, 'C': 2, 'D': 9, 'E': 11}
    simplified_distances = {v: d for v, d in distances.items() if d != float('inf')}

    print(f"\nПеревірка результату:")
    print(f"Очікуваний результат: {expected}")
    print(f"Отриманий результат:  {simplified_distances}")
    print(f"Результат правильний: {simplified_distances == expected}")

    # Додатковий приклад з більш складним графом
    print("\n" + "=" * 60)
    print("ДОДАТКОВИЙ ПРИКЛАД - СКЛАДНІШИЙ ГРАФ")
    print("=" * 60)

    complex_graph = {
        'S': [('A', 7), ('B', 2), ('C', 3)],
        'A': [('B', 3), ('D', 4)],
        'B': [('D', 4), ('H', 1)],
        'C': [('L', 2)],
        'D': [('F', 5)],
        'F': [('H', 3)],
        'H': [('G', 2)],
        'L': [('I', 4), ('J', 4)],
        'I': [('K', 6), ('J', 6)],
        'J': [('K', 4)],
        'K': [('G', 4)],
        'G': []
    }

    print("\nСкладний граф:")
    for vertex, edges in complex_graph.items():
        edges_str = ", ".join([f"{neighbor}({weight})" for neighbor, weight in edges])
        print(f"{vertex}: {edges_str if edges else 'кінцева вершина'}")

    complex_graph_obj = Graph()
    complex_graph_obj.add_edges_from_dict(complex_graph)

    distances_complex, previous_complex = dijkstra(complex_graph_obj, 'S')
    print_results(distances_complex, previous_complex, 'S')


if __name__ == "__main__":
    demo_algorithm()
