# Function to find root parent of a node
def find(parent, i):
    # Follow parent links until root is found
    while parent[i] != i:
        i = parent[i]
    return i


# Kruskal's algorithm function
def kruskal(V, edges):

    # Step 1: Sort edges based on weight (Bubble Sort used for simplicity)
    n = len(edges)
    for i in range(n):
        for j in range(n - i - 1):
            if edges[j][2] > edges[j + 1][2]:
                edges[j], edges[j + 1] = edges[j + 1], edges[j]

    # Step 2: Initialize parent array (each node is its own parent)
    parent = [i for i in range(V)]

    mst_cost = 0  # total cost of MST

    print("\nMST Edges:")

    # Step 3: Process each edge in sorted order
    for i in range(n):
        u = edges[i][0]
        v = edges[i][1]
        w = edges[i][2]

        # Find root parents of u and v
        root_u = find(parent, u)
        root_v = find(parent, v)

        # If they are in different sets, include this edge
        if root_u != root_v:
            print(u, "-", v, ":", w)
            mst_cost += w

            # Union operation (connect both sets)
            parent[root_v] = root_u

    print("\nTotal MST Cost:", mst_cost)


# Main function
def main():
    # Input number of vertices and edges
    V = int(input("Enter number of vertices: "))
    E = int(input("Enter number of edges: "))

    edges = []

    print("Enter edges (u v w):")

    # Input edges with weights
    for i in range(E):
        u, v, w = map(int, input().split())
        edges.append([u, v, w])

    # Call Kruskal function
    kruskal(V, edges)


# Program starts here
if __name__ == "__main__":
    main()