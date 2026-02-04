# Graph represented as adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}


# Iterative DFS using stack
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    result = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            result.append(node)
            # Add neighbors in reverse order to maintain left-to-right traversal
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return result


# Recursive DFS
def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set()

    visited.add(node)
    print(node, end=' ')

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)

    return visited


# DFS to find path between two nodes
def dfs_find_path(graph, start, end, path=None):
    if path is None:
        path = []

    path = path + [start]

    if start == end:
        return path

    for neighbor in graph[start]:
        if neighbor not in path:
            new_path = dfs_find_path(graph, neighbor, end, path)
            if new_path:
                return new_path

    return None


# DFS to find all paths
def dfs_all_paths(graph, start, end, path=None):
    if path is None:
        path = []

    path = path + [start]

    if start == end:
        return [path]

    paths = []
    for neighbor in graph[start]:
        if neighbor not in path:
            new_paths = dfs_all_paths(graph, neighbor, end, path)
            for p in new_paths:
                paths.append(p)

    return paths


# Test the implementations
print("Graph:", graph)
print("\n--- Iterative DFS from 'A' ---")
print(dfs_iterative(graph, 'A'))

print("\n--- Recursive DFS from 'A' ---")
dfs_recursive(graph, 'A')

print("\n\n--- Find path from 'A' to 'F' ---")
print(dfs_find_path(graph, 'A', 'F'))

print("\n--- Find all paths from 'A' to 'F' ---")
print(dfs_all_paths(graph, 'A', 'F'))

# Example with numbers
print("\n\n=== Numeric Graph Example ===")
numeric_graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [],
    5: [8],
    6: [],
    7: [],
    8: []
}

print("Graph:", numeric_graph)
print("DFS from node 1:", dfs_iterative(numeric_graph, 1))