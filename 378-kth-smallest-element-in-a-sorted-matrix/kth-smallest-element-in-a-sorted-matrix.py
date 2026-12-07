class Solution(object):
    def kthSmallest(self, matrix, k):
        check = []
        for raw in matrix:
            check += list(el for el in raw)
        return sorted(check)[k-1]