
import heapq

def dijkstra(g, start):
    dist = {v: float('inf') for v in g}
    parent = {v: None for v in g}
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        d, v = heapq.heappop(pq)
        if d > dist[v]:
            continue
        for n, w in g[v]:
            if d + w < dist[n]:
                dist[n] = d + w
                parent[n] = v
                heapq.heappush(pq, (dist[n], n))

    return dist, parent

g = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}

dist, parent = dijkstra(g, 0)
print("Shortest Paths:", dist)

for v in dist:
    path, x = [], v
    while x is not None:
        path.append(x)
        x = parent[x]
    print(f"Node {v}: Path = {' -> '.join(map(str, path[::-1]))}")
