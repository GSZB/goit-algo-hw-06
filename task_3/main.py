import heapq
import networkx as nx

G = nx.Graph()

stations = [
    "Central", "North", "South", "East", "West",
    "Airport", "Harbor", "University", "Stadium", "Old Town"
]

G.add_nodes_from(stations)

connections = [
    ("Central", "North"),
    ("Central", "South"),
    ("Central", "East"),
    ("Central", "West"),
    ("North", "University"),
    ("South", "Stadium"),
    ("East", "Airport"),
    ("West", "Harbor"),
    ("Old Town", "Central"),
    ("Old Town", "Harbor"),
    ("Stadium", "University")
]

weights = {
    ("Central", "North"): 4,
    ("Central", "South"): 6,
    ("Central", "East"): 3,
    ("Central", "West"): 5,
    ("North", "University"): 5,
    ("South", "Stadium"): 4,
    ("East", "Airport"): 7,
    ("West", "Harbor"): 2,
    ("Old Town", "Central"): 3,
    ("Old Town", "Harbor"): 6,
    ("Stadium", "University"): 3
}

for (u, v), w in weights.items():
    G.add_edge(u, v, weight=w)

def dijkstra(graph, start):
    # Priority queue: (distance, node)
    pq = [(0, start)]

    distances = {node: float("inf") for node in graph.nodes}
    distances[start] = 0

    previous = {node: None for node in graph.nodes}

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_distance > distances[current_node]:
            continue

        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor]["weight"]
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(pq, (new_distance, neighbor))

    return distances, previous

def restore_path(prev, start, target):
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    if path[0] == start:
        return path
    return None


all_shortest_paths = {}

for start in G.nodes:
    dist, prev = dijkstra(G, start)
    all_shortest_paths[start] = {
        target: {
            "distance": dist[target],
            "path": restore_path(prev, start, target)
        }
        for target in G.nodes
    }

for start in all_shortest_paths:
    print(f"\n### Shortest paths from {start}:")
    for target, info in all_shortest_paths[start].items():
        print(f"{start} → {target}: distance={info['distance']}, path={info['path']}")
