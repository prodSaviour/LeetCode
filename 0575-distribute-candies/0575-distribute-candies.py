class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        totalCandy = int(len(candyType)/2)
        uniqueCandy = len(set(candyType))
        if (totalCandy <= uniqueCandy ):
            return totalCandy
        else:
            return uniqueCandy