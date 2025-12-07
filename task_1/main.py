import networkx as nx
import matplotlib.pyplot as plt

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

plt.figure(figsize=(10, 7))
pos = nx.spring_layout(G, seed=42)

nx.draw_networkx_nodes(G, pos, node_color="skyblue", node_size=900)
nx.draw_networkx_edges(G, pos, edge_color="gray", width=2)
nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold")

plt.title("City Transport Network Graph", fontsize=14)
plt.axis("off")
plt.show()

print("Number of stations (nodes):", G.number_of_nodes())
print("Number of connections (edges):", G.number_of_edges())

print("\nDegrees (number of connections per station):")
degrees = dict(G.degree())
for station, degree in degrees.items():
    print(f"{station}: {degree}")
