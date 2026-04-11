class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minProfit = float('inf')
        maxProfit = 0

        for price in prices:
            minProfit = min(minProfit,price)
            profit = price - minProfit
            maxProfit = max(maxProfit,profit)
        return maxProfit