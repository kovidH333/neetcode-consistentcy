class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        a = prices[0]
        profit = 0
        for i in range(1, len(prices)):
            if a>prices[i]:
                a = prices[i]
            else:
                profit += (prices[i]-a)
                a = prices[i]
        return profit
            
