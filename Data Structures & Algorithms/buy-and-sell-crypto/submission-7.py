class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        mini = 10001
        profit = 0

        for i in range(n):
            if prices[i] - mini > profit:
                profit = prices[i] - mini
            if prices[i] < mini:
                mini = prices[i]
        
        return profit
            