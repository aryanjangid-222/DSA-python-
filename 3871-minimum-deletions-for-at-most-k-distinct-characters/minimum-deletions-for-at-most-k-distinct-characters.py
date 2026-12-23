class Solution(object):
    def minDeletion(self, s, k):
        res = [0] * 26
        for el in s:
            res[ord(el) - ord('a')] += 1

        res.sort()
        return sum(res[:26 - k])