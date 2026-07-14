from collections import deque, defaultdict
from typing import List, Tuple, Dict, Set

# Вхідні дані (початкова мережа)
edges = [
    ("Термінал 1", "Склад 1", 25),
    ("Термінал 1", "Склад 2", 20),
    ("Термінал 1", "Склад 3", 15),
    ("Термінал 2", "Склад 3", 15),
    ("Термінал 2", "Склад 4", 30),
    ("Термінал 2", "Склад 2", 10),
    ("Склад 1", "Магазин 1", 15),
    ("Склад 1", "Магазин 2", 10),
    ("Склад 1", "Магазин 3", 20),
    ("Склад 2", "Магазин 4", 15),
    ("Склад 2", "Магазин 5", 10),
    ("Склад 2", "Магазин 6", 25),
    ("Склад 3", "Магазин 7", 20),
    ("Склад 3", "Магазин 8", 15),
    ("Склад 3", "Магазин 9", 10),
    ("Склад 4", "Магазин 10", 20),
    ("Склад 4", "Магазин 11", 10),
    ("Склад 4", "Магазин 12", 15),
    ("Склад 4", "Магазин 13", 5),
    ("Склад 4", "Магазин 14", 10),
]


def edmonds_karp(
    network_edges: List[Tuple[str, str, float]], source: str, sink: str
) -> Tuple[float, List[Tuple[List[Tuple[str, str]], float, float]]]:
    """
    Знаходить максимальний потік у мережі за допомогою алгоритму Едмондса-Карпа.
    """
    # Ініціалізація матриці пропускної спроможності та графу суміжності
    capacity: Dict[str, Dict[str, float]] = defaultdict(lambda: defaultdict(float))
    graph: Dict[str, Set[str]] = defaultdict(set)

    for u, v, c in network_edges:
        capacity[u][v] += c
        graph[u].add(v)
        graph[v].add(u)

    max_flow = 0.0
    steps = []

    while True:
        # Пошук в ширину (BFS) для знаходження найкоротшого шляху
        parent: Dict[str, str] = {source: ""}
        queue = deque([source])

        while queue and sink not in parent:
            u = queue.popleft()
            for v in graph[u]:
                if v not in parent and capacity[u][v] > 0:
                    parent[v] = u
                    queue.append(v)

        # Якщо шляху до стоку немає, алгоритм завершує роботу
        if sink not in parent:
            break

        # Визначення величини потоку на знайденому шляху
        path_flow = float("inf")
        v = sink
        path = []

        while v != source:
            u = parent[v]
            path.append((u, v))
            path_flow = min(path_flow, capacity[u][v])
            v = u

        path.reverse()

        # Оновлення залишкових пропускних здатностей ребер
        for u, v in path:
            capacity[u][v] -= path_flow
            capacity[v][u] += path_flow

        max_flow += path_flow
        steps.append((path, path_flow, max_flow))

    return max_flow, steps


def build_augmented_network(
    base_edges: List[Tuple[str, str, int]],
    super_source: str = "Джерело",
    super_sink: str = "Сток",
) -> List[Tuple[str, str, float]]:
    """
    Автоматично знаходить джерела та стоки у базовій мережі
    і підключає їх до віртуального Джерела та Стоку з нескінченною пропускною здатністю.
    """
    all_nodes = set()
    has_incoming = set()
    has_outgoing = set()

    for u, v, _ in base_edges:
        all_nodes.update([u, v])
        has_outgoing.add(u)
        has_incoming.add(v)

    # Джерела (Термінали): мають вихідні ребра, але не мають вхідних у базовому графі
    terminals = all_nodes - has_incoming
    # Стоки (Магазини): мають вхідні ребра, але не мають вихідних
    shops = all_nodes - has_outgoing

    # Копіюємо базову мережу (з приведенням ваг до float)
    augmented_network = [(u, v, float(c)) for u, v, c in base_edges]

    # Додаємо зв'язки з супер-джерелом та супер-стоком
    for terminal in terminals:
        augmented_network.append((super_source, terminal, float("inf")))

    for shop in shops:
        augmented_network.append((shop, super_sink, float("inf")))

    return augmented_network


if __name__ == "__main__":
    source_node = "Джерело"
    sink_node = "Сток"

    network = build_augmented_network(edges, source_node, sink_node)
    max_flow_value, steps_log = edmonds_karp(network, source_node, sink_node)

    print(f"Максимальний потік: {max_flow_value}")
    print("\nШляхи збільшення потоку:")

    for i, (path, flow, total) in enumerate(steps_log, 1):
        route = " -> ".join([path[0][0]] + [v for _, v in path])
        print(f"{i:2d}. {route}: +{flow:.1f}, сумарно {total:.1f}")
