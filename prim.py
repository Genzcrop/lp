import sys

def prim_mst(graph, V):
    selected = [False] * V
    selected[0] = True  # start from node 0

    edge_count = 0
    total_cost = 0

    print("\nMST Edges:")

    while edge_count < V - 1:
        minimum = sys.maxsize
        x = y = 0

        for i in range(V):
            if selected[i]:
                for j in range(V):
                    if not selected[j] and graph[i][j] != 0:
                        if graph[i][j] < minimum:
                            minimum = graph[i][j]
                            x = i
                            y = j

        print(x, "-", y, ":", minimum)
        total_cost += minimum
        selected[y] = True
        edge_count += 1

    print("\nTotal MST Cost:", total_cost)


def main():
    V = int(input("Enter number of vertices: "))
    E = int(input("Enter number of edges: "))

    # adjacency matrix
    graph = [[0 for _ in range(V)] for _ in range(V)]

    print("Enter edges (u v w):")
    for _ in range(E):
        u, v, w = map(int, input().split())
        graph[u][v] = w
        graph[v][u] = w   # undirected graph

    prim_mst(graph, V)


if __name__ == "__main__":
    main()