class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        prev = prices[0]
        profit = 0

        for n in prices:
            aux = n - prev
            profit = max(profit, aux)
            if n < prev:
                prev = n

        return profit

    # time = O(n), space = O(1)