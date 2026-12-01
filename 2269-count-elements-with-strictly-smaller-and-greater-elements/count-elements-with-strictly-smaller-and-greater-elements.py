class Solution(object):
    def countElements(self, nums):
        nums.sort()
        if nums[0] == nums[-1]:
            return  0
        return len(nums) - nums.count(nums[0]) - nums.count(nums[-1])