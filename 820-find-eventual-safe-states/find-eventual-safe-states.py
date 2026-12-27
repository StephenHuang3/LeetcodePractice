from collections import defaultdict


class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        N = len(graph)
        adj = defaultdict(list)
        for i in range(N):
            adj[i] = graph[i]

        terminals = set()
        visit = {}

        def dfs(cur):
            # print("dfs", cur)
            if cur in terminals:
                return True
            if cur in visit:
                return False

            if cur in visit:
                return cur in terminals
            visit[cur] = True
            for child in adj[cur]:
                if not dfs(child):
                    # print("loop detected", child)
                    return False
            visit[cur] = False
            # print("terminal add", cur)
            terminals.add(cur)
            return True

        for i in range(N):
            dfs(i)

        return sorted(list(terminals))