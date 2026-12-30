from functools import lru_cache

def tsp(g):
    n = len(g)

    @lru_cache(None)
    def visit(mask, pos):
        if mask == (1 << n) - 1:
            return g[pos][0]

        ans = float('inf')
        for i in range(n):
            if not mask & (1 << i):
                ans = min(ans, g[pos][i] + visit(mask | (1 << i), i))
        return ans

    return visit(1, 0)

g = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

print("TSP Minimum Cost:", tsp(g))
