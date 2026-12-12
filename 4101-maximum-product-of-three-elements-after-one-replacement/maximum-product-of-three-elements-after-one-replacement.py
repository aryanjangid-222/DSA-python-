class Solution(object):
    def maxProduct(self, nums):
        check = sorted(list(abs(el) for el in nums))
        return 100000*check[-1]*check[-2]