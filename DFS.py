def dfs(graph, node, visited):
    visited.add(node)
    print(node, end=" ")

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
def main():
    graph = {}

    # Input number of vertices and edges
    vertices = int(input("Enter number of vertices: "))
    edges = int(input("Enter number of edges: "))

    # Initialize adjacency list
    for i in range(vertices):
        graph[i] = []

    print("Enter edges (u v):")
    for _ in range(edges):
        u, v = map(int, input().split())

        # Since graph is undirected
        graph[u].append(v)
        graph[v].append(u)

    visited = set()

    print("\nDFS Traversal:")
    
    # For disconnected graph
    for i in range(vertices):
        if i not in visited:
            dfs(graph, i, visited)


if __name__ == "__main__":
    main()