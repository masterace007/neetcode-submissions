class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cost = 0
        record = 0
        for i in range(len(prices)-1, -1, -1):
            if record == 0:
                record = prices[i]
            else:
                record = max(record,prices[i])
                cost = max(cost,record - prices[i])
        return cost
        