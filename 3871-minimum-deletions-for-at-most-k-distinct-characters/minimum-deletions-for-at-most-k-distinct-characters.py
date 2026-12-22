class Solution(object):
    def minDeletion(self, s, k):
        freq = [0] * 26
        for c in s:
            freq[ord(c) - ord('a')] += 1

        freq.sort()

        return sum(freq[:26 - k])