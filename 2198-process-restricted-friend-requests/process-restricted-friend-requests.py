from collections import defaultdict


class UnionFind:
    def __init__(self, n, restrictions):
        self.parent = [i for i in range(n)]
        self.size_set = [set() for i in range(n)]
        for i in range(n):
            self.size_set[i].add(i)
        self.restrictions = defaultdict(set)
        for a, b in restrictions:
            self.restrictions[a].add(b)
            self.restrictions[b].add(a)

        # print(self.parent)


    def find_parent(self, node):
        cur = self.parent[node]
        while cur != self.parent[self.parent[cur]]:
            cur = self.parent[self.parent[cur]]
        
        self.parent[node] = cur
        return cur

    def union(self, a, b):
        parent_a = self.find_parent(a)
        parent_b = self.find_parent(b)

        if parent_b == parent_a:
            # print("b parent eq a parent", a, b)
            return True

        if len(self.size_set[parent_a]) > len(self.size_set[parent_b]):
            return self.union(b, a)

        for p1 in self.size_set[parent_a]:
            if p1 in self.restrictions:
                for enemy in self.restrictions[p1]:
                    # print("checking", a, b, p1, enemy, self.size_set[parent_b])
                    if enemy in self.size_set[parent_b]:
                        # print("merge", a, b, "fail", p1, enemy)
                        return False

        self.size_set[parent_b] = self.size_set[parent_b].union(self.size_set[parent_a])
        self.size_set[parent_a] = self.size_set[parent_b]
        self.parent[parent_a] = parent_b

        return True


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = UnionFind(n, restrictions)
        res = []
        for p1, p2 in requests:
            res.append(uf.union(p1, p2))
        
        return res
        