class Solution(object):
    def sortedSquares(self, nums):
        res = []
        for i in range(len(nums)):
            sq = nums[i]**2
            #print(sq)
            res.append(sq)
            #print(res)
        res = sorted(res)
        return res
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        