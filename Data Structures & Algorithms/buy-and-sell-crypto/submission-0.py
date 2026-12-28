class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = float('inf')
        maxProfit = 0 
        for price in prices:
            maxProfit= max(maxProfit,price-minPrice)
            minPrice= min(minPrice,price)
        print(maxProfit)
        return maxProfit