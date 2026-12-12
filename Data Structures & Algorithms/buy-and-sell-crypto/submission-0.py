class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        curr_profit = prices[0]
        for i, price in enumerate(prices):
            curr_profit = min(curr_profit, price)
            profit = price - curr_profit
            maxprofit = max(maxprofit, profit)
        return maxprofit
