class Solution(object):
    def arrayChange(self, nums, operations):
        check = {}
        res = [el for el in nums]
        for i in range(len(nums)):
            check[nums[i]] = i
        for el in operations:
            i = check[el[0]]
            res[i] = el[1]
            check[el[1]] = i
        return res