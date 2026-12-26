from collections import defaultdict


class Solution:
    def loudAndRich(self, richer: list[list[int]], quiet: list[int]) -> list[int]:
        N = len(quiet)
        graph = defaultdict(list)
        for a, b in richer:
            graph[b].append(a)

        answer = [None] * N

        def dfs(cur):
            if answer[cur] is None:
                answer[cur] = cur
                for child in graph[cur]:
                    cand = dfs(child)
                    if quiet[cand] < quiet[answer[cur]]:
                        answer[cur] = cand
            return answer[cur]
        
        for i in range(N):
            dfs(i)

        return answer