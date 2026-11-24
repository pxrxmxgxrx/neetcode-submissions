class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                today = prices[j] - prices[i]
                res = max(today, res)

        return res
        