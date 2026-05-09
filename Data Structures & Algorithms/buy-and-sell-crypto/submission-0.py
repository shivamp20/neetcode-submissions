class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        for i in range(len(prices)):
            j=i+1
            while j<len(prices):
                temp_profit=prices[j]-prices[i]
            # print(temp_profit)
                profit=max(profit,temp_profit)
                j+=1
        return profit        
        