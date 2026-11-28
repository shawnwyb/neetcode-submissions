class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0
        if len(prices) < 2:
            return result
        l = 0
        r = 1
        while r < len(prices):
            if prices[l] < prices[r]:
                result = max(result, prices[r] - prices[l])
                r += 1
            else:
                l = r
                r += 1
        return result