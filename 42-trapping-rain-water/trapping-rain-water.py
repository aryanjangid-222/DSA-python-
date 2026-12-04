class Solution(object):
    def trap(self, height):
        if height == range(len(height)):
            return 0
        res = 0
        high = 0
        test = sorted(height,reverse = True)
        l = len(height)
        for i in range(l-1):
            if height[i] > high:
                high = height[i]
                test.remove(high)
                continue
            if height[i] < test[0]:
                res += min(high,test[0]) - height[i]
            test.remove(height[i])
        return res
        