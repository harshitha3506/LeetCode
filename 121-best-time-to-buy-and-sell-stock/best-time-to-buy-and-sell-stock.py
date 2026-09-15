class Solution(object):
    def maxProfit(self, prices):
        l,r = 0,1
        profit=0
        while r<len(prices):
            if prices[r]> prices[l]:
                 maxprofit = prices[r]-prices[l]
                 if maxprofit > profit:
                    profit = maxprofit
            else:
                l=r
            r=r+1
        return profit


        """
        :type prices: List[int]
        :rtype: int
        """
        