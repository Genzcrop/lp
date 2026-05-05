import heapq

def dijkstra(g, s):
    d = {i: float('inf') for i in g}
    d[s] = 0
    pq = [(0, s)]

    while pq:
        dist, u = heapq.heappop(pq)
        for v, w in g[u]:
            if dist + w < d[v]:
                d[v] = dist + w
                heapq.heappush(pq, (d[v], v))
    return d

# input
g = {}
n = int(input("Nodes: "))
for _ in range(n):
    g[input("Node: ")] = []

e = int(input("Edges: "))
for _ in range(e):
    u, v, w = input("u v w: ").split()
    g[u].append((v, int(w)))

s = input("Start: ")
print(dijkstra(g, s))