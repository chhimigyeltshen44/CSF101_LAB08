# Create an undirected graph using an adjacency list

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'E'],
    'D': ['B'],
    'E': ['B', 'C']
}

print("Graph Representation:")
for node, neighbors in graph.items():
    print(f"{node} -> {neighbors}")