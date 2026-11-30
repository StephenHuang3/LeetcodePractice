class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # find cheapest item
        # if buying another item gives enough free copies s.t. its cheaper than cheapest item, buy
        # use DP to figure out which cheaper items to buy
        # dp = [0] * (budget + 1)

        # mn = min(i[1] for i in items)
        # # print(mn)
        # for factor, price in items:
        #     cnt = sum(1 for other_factor, _ in items if other_factor % factor == 0)
        #     for j in range(budget, price - 1, -1):
        #         if dp[j] < dp[j - price] + cnt:
        #             dp[j] = dp[j - price] + cnt
        # return max(dp[j] + (budget - j) // mn for j in range(len(dp)))

        factors, prices = zip(*items)
        have = [0] * (max(factors) + 1)  # have[f]: items with factor f
        for factor in factors:
            have[factor] += 1
        gains = {factor: sum(have[factor::factor]) for factor in set(factors)}  # every factor-th cell is a multiple

        cheapest = min(prices)
        best = [money // cheapest for money in range(budget + 1)]  # no first copies yet: everything goes to the cheapest item
        for factor, price in items:
            if (gain := gains[factor]) > price // cheapest:  # else the same money buys as many copies of the cheapest item
                for money in range(budget, price - 1, -1):  # backwards: one first copy per item
                    best[money] = max(best[money], best[money - price] + gain)
        return best[budget]
