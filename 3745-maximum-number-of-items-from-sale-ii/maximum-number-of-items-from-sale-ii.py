class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        items.sort(key = lambda i: i[1])
        factor, price = zip(*items)
        have = [0] * (max(factor) + 1)
        for fac in factor:
            have[fac] += 1

        gain = {fac: sum(have[fac::fac]) for fac in set(factor)}
        # print(gain)

        cheapest = min(price)
        pick = 0
        out = 0

        while budget > 0 and pick < len(items):
            if price[pick] // 2 >= cheapest:
                break
            if gain[factor[pick]] > 1:
                max_buy = min(gain[factor[pick]] - 1, budget // price[pick])
                # print("budget", budget, items[pick], max_buy)
                budget -= price[pick] * max_buy
                out += max_buy * 2
            pick += 1

        return out + budget // cheapest
