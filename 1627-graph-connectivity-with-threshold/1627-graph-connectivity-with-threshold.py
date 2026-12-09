
class DSU:
    def __init__(self, n):
        self.parent = list(range(n + 1))
        self.rank = [0] * (n + 1)

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX == rootY:
            return

        if self.rank[rootX] < self.rank[rootY]:
            self.parent[rootX] = rootY
        elif self.rank[rootX] > self.rank[rootY]:
            self.parent[rootY] = rootX
        else:
            self.parent[rootY] = rootX
            self.rank[rootX] += 1


class Solution:
    def areConnected(self, n: int, threshold: int, queries: List[List[int]]) -> List[bool]:

        dsu = DSU(n)

        # Connect cities sharing a divisor greater than threshold
        for d in range(threshold + 1, n + 1):
            for multiple in range(2 * d, n + 1, d):
                dsu.union(d, multiple)

        # Answer queries
        ans = []

        for a, b in queries:
            ans.append(dsu.find(a) == dsu.find(b))

        return ans
