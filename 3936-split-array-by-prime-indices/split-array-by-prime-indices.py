class Solution(object):
    def splitArray(self, nums):
        l = len(nums)
        if l <= 2:
            return abs(sum(nums))
        check = [False] * l
        for i in range(2,int(l ** 0.5) + 1):
            if check[i]:
                continue
            for j in range(i*i,l,i):
                check[j] = True
        check[0] = True
        check[1] = True
        sum_a = 0
        sum_b = 0
        for i,el in enumerate(check):
            if el:
                sum_b += nums[i]
            else:
                sum_a += nums[i]
        return abs(sum_a - sum_b)