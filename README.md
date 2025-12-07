Task 2 — DFS and BFS Pathfinding in the Transport Network Graph

🚇 Graph Description

This graph models a simplified real-world city transport network, consisting of stations (nodes) and transport routes (edges).
The graph was created in Task 1 using NetworkX and includes 10 stations such as Central, North, Airport, and Old Town.

⸻

🔍 Goal of the Task
	1.	Implement DFS (Depth-First Search) and BFS (Breadth-First Search) algorithms for pathfinding in the graph created earlier.
	2.	Compare the results of both algorithms.
	3.	Explain why the obtained paths differ.

⸻

✔ DFS Implementation

DFS explores a graph by going as deep as possible before backtracking. The path found by DFS is not guaranteed to be the shortest — instead, it depends on the order of neighbors and the structure of the graph.

⸻

✔ BFS Implementation

BFS explores the graph level by level, visiting all neighbors at the current distance first.
Because of this property, BFS always finds the shortest path (in terms of number of edges) in an unweighted graph.

⸻

📊 Comparison of Results

For the test case:
	•	Start: Old Town
	•	Goal: Airport

| Algorithm | Resulting Path | Characteristics |
|----------|----------------|-----------------|
| **DFS**  | A long, irregular path (depends on neighbor ordering) | Not guaranteed shortest, explores deep branches first |
| **BFS**  | Old Town → Central → East → Airport | Always finds the shortest path in an unweighted graph |

🧠 Why Are the Paths Different?

📌 DFS
	•	DFS goes deep into the graph before exploring alternatives.
	•	It may go in the “wrong direction” first.
	•	The resulting path depends on the order in which neighbors are processed.
	•	DFS does not minimize distance.

📌 BFS
	•	BFS checks all stations at distance 1, then distance 2, and so on.
	•	It systematically expands outward from the start node.
	•	In an unweighted graph, BFS always finds the shortest path.
	•	That is why in this graph it finds the direct 3-edge route via Central → East.

⸻

🧾 Conclusion
	•	DFS and BFS produce different paths because they explore the graph differently.
	•	DFS gives a depth-prioritized path — not necessarily optimal.
	•	BFS always returns the shortest path.
	•	In real transport networks, BFS is more suitable for route planning, while DFS can be useful for exploring network structure.
