class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low = prices[0]             
        pro = 0                     

        for p in prices:
            if p < low:             
                low = p
                
            else:
                pro = max(pro, p - low)   

        return pro
        