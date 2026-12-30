
import heapq

def prim(graph, start):
    visited = set()
    mst = []
    edges = [(0, start, None)]

    while edges:
        w, v, p = heapq.heappop(edges)
        if v in visited:
            continue

        visited.add(v)
        if p is not None:
            mst.append((p, v, w))

        for n, wt in graph[v]:
            if n not in visited:
                heapq.heappush(edges, (wt, n, v))

    return mst

graph = {
    0: [(1, 2), (3, 6)],
    1: [(0, 2), (2, 3), (3, 8), (4, 5)],
    2: [(1, 3), (4, 7)],
    3: [(0, 6), (1, 8), (4, 9)],
    4: [(1, 5), (2, 7), (3, 9)]
}

print("MST:", prim(graph, 0))
