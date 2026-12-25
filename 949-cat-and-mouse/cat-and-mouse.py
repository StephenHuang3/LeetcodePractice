
from collections import deque, defaultdict


class Solution:
    def catMouseGame(self, graph: list[list[int]]) -> int:
        N = len(graph)
        DRAW, MOUSE, CAT = 0, 1, -1

        color = defaultdict(int)

        def parents(m, c, t):
            if t == 1:  # Current state is mouse's turn.
                # Previous player was cat.
                for c2 in graph[c]:
                    if c2:
                        yield (m, c2, -t)
            else:  # Current state is cat's turn.
                # Previous player was mouse.
                for m2 in graph[m]:
                    yield (m2, c, -t)

        deg = {}

        for m in range(N):
            for c in range(N):
                deg[m, c, 1] = len(graph[m])
                deg[m, c, -1] = len(graph[c]) - (0 in graph[c])

        q = deque()

        for i in range(N):
            for t in [-1, 1]:
                color[0, i, t] = MOUSE
                q.append((0, i, t, MOUSE))

                if i > 0:
                    color[i, i, t] = CAT
                    q.append((i, i, t, CAT))

        while q:
            m, c, t, w = q.popleft()

            for m2, c2, t2 in parents(m, c, t):
                if color[m2, c2, t2] == DRAW:
                    if t2 == w:
                        color[m2, c2, t2] = w
                        q.append((m2, c2, t2, w))
                    else:
                        deg[m2, c2, t2] -= 1

                        if deg[m2, c2, t2] == 0:
                            color[m2, c2, t2] = -t2
                            q.append((m2, c2, t2, -t2))

        return color[1, 2, 1] if color[1,2,1] >= 0 else 2
