# Graph with functions to add vertices, edges, and display

graph = {}

def add_vertex(vertex):
    if vertex not in graph:
        graph[vertex] = []

def add_edge(v1, v2):
    if v1 in graph and v2 in graph:
        graph[v1].append(v2)
        graph[v2].append(v1)

def display_graph():
    print("Graph Representation:")
    for node, neighbors in graph.items():
        print(f"{node} -> {neighbors}")

# Add vertices
for v in ['A', 'B', 'C', 'D']:
    add_vertex(v)

# Add edges
add_edge('A', 'B')
add_edge('A', 'C')
add_edge('B', 'D')

display_graph()