from collections import deque

def bfs(graph, start, visited):
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


def main():
    graph = {}

    vertices = int(input("Enter number of vertices: "))
    edges = int(input("Enter number of edges: "))

    # Initialize graph
    for i in range(vertices):
        graph[i] = []

    print("Enter edges (u v):")
    for _ in range(edges):
        u, v = map(int, input().split())

        # Undirected graph
        graph[u].append(v)
        graph[v].append(u)

    visited = set()

    print("\nBFS Traversal:")

    # For disconnected graph
    for i in range(vertices):
        if i not in visited:
            bfs(graph, i, visited)


if __name__ == "__main__":
    main()