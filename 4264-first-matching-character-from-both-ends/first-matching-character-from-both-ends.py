class Solution(object):
    def firstMatchingIndex(self, s):
        l = len(s)
        for i in range(l//1):
            if s[i] == s[l-i-1]:
                return i
        return -1