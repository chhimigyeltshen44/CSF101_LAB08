from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

# ── 1. Number of Vertices ─────────────────────────────
num_vertices = len(graph)

# ── 2. Number of Edges ────────────────────────────────
# Each edge is counted twice in undirected graph, so divide by 2
num_edges = sum(len(neighbors) for neighbors in graph.values()) // 2

# ── 3. Degree of Each Vertex ──────────────────────────
degrees = {node: len(neighbors) for node, neighbors in graph.items()}

# ── 4. Is the Graph Connected? ────────────────────────
def is_connected(graph):
    start = next(iter(graph))           # Pick any starting node
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return len(visited) == len(graph)   # Connected if all nodes visited

# ── 5. Is the Graph Directed or Undirected? ───────────
def is_undirected(graph):
    for node in graph:
        for neighbor in graph[node]:
            if node not in graph[neighbor]:  # Reverse edge missing = directed
                return False
    return True

# ── Display Results ───────────────────────────────────
print(f"Number of vertices: {num_vertices}")
print(f"Number of edges: {num_edges}")
print()
print("Degree of each vertex:")
for node, degree in degrees.items():
    print(f"{node}: {degree}")
print()
print("The graph is connected." if is_connected(graph) else "The graph is not connected.")
print("The graph is undirected." if is_undirected(graph) else "The graph is directed.")