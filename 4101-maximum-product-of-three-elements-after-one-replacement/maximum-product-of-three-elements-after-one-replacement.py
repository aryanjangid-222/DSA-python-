class Solution(object):
    def maxProduct(self, nums):
        check = sorted(nums)
        if check[0]*check[1] >= check[-1]*check[-2]:
            if abs(check[0]*check[-1]) >= check[0]*check[1]:
                return abs(check[0]*check[-1]*100000)
            else:
                return check[0]*check[1]*100000
        elif abs(check[0]*check[-1]) >= check[-1]*check[-2]:
            return abs(check[0]*check[-1]*100000)
        else:
            return check[-1]*check[-2]*100000