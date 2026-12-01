class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        if not dungeon:
            return 1

        R, C = len(dungeon), len(dungeon[0])
        
        dungeon[-1][-1] = max(1, -1 * dungeon[-1][-1] + 1)
        # print(dungeon)
        for c in range(C - 2, -1, -1):
            print("c", c)
            if dungeon[-1][c] > 0:
                dungeon[-1][c] = max(dungeon[-1][c + 1] - dungeon[-1][c], 1)
            else:
                dungeon[-1][c] = dungeon[-1][c + 1] + -1 * dungeon[-1][c]

        # print(dungeon)

        for r in range(R - 2, -1, -1):
            for c in range(C - 1, -1, -1):
                min_nei = min(dungeon[r + 1][c], dungeon[r][c + 1]) if c + 1 < C else dungeon[r + 1][c]
                if dungeon[r][c] > 0:
                    dungeon[r][c] = max(min_nei - dungeon[r][c], 1)
                else:
                    dungeon[r][c] = min_nei + -1 * dungeon[r][c]

        # print(dungeon)
        return dungeon[0][0]