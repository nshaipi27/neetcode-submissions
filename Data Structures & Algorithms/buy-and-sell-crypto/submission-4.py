class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        curr_min = float('inf')

        for i in range(len(prices)):
            curr_min = min(curr_min, prices[i])
            curr_profit = prices[i] - curr_min
            max_profit = max(curr_profit, max_profit)
        return max_profit

            

            
