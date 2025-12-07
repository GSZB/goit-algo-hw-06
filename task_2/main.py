import networkx as nx
from collections import deque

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

G.add_edges_from(connections)

def dfs(graph, start, goal):
    stack = [(start, [start])]
    visited = set()

    while stack:
        node, path = stack.pop()

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor in reversed(list(graph.neighbors(node))):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))

    return None

def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        node, path = queue.popleft()

        if node == goal:
            return path

        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None

start = "Old Town"
goal = "Airport"

dfs_path = dfs(G, start, goal)
bfs_path = bfs(G, start, goal)

print("DFS Path:", dfs_path)
print("BFS Path:", bfs_path)
