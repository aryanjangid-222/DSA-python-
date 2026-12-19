class Solution(object):
    def isPrefixString(self, s, words):
        pre = ""
        for el in words:
            pre += el
            if pre == s:
                return True
            elif len(pre) >= len(s):
                return False
        return False