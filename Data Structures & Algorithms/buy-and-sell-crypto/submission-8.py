class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        mini = 10001
        profit = 0

        for i in range(n):
            diff = prices[i] - mini
            
            profit = max(diff,profit)

            mini = min(mini, prices[i])
        
        return profit
            