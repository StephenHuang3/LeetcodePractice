class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # find cheapest item
        # if buying another item gives enough free copies s.t. its cheaper than cheapest item, buy
        # use DP to figure out which cheaper items to buy
        dp = [0] * (budget + 1)

        mn = min(i[1] for i in items)
        # print(mn)
        for factor, price in items:
            cnt = sum(1 for other_factor, _ in items if other_factor % factor == 0)
            for j in range(budget, price - 1, -1):
                if dp[j] < dp[j - price] + cnt:
                    dp[j] = dp[j - price] + cnt
        return max(dp[j] + (budget - j) // mn for j in range(len(dp)))

        
