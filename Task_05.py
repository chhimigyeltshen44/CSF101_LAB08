from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

# ── BFS ──────────────────────────────────────────────
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result

# ── DFS ──────────────────────────────────────────────
def dfs(graph, start):
    visited = set()
    result = []

    def dfs_recursive(node):
        visited.add(node)
        result.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs_recursive(neighbor)

    dfs_recursive(start)
    return result

# ── Run both traversals ───────────────────────────────
bfs_result = bfs(graph, 'A')
dfs_result = dfs(graph, 'A')

print("BFS Traversal starting from A:")
print(' '.join(bfs_result))
print()
print("DFS Traversal starting from A:")
print(' '.join(dfs_result))
print()

# ── Comparison Table ──────────────────────────────────
print("=" * 75)
print(f"{'Algorithm':<12} {'Data Structure':<20} {'Traversal Order':<18} {'Suitable For'}")
print("=" * 75)
print(f"{'BFS':<12} {'Queue':<20} {' '.join(bfs_result):<18} Shortest path in unweighted graph")
print(f"{'DFS':<12} {'Stack / Recursion':<20} {' '.join(dfs_result):<18} Exploring deep paths")
print("=" * 75)