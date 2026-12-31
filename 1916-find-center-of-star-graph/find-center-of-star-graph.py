class Solution(object):
    def findCenter(self, edges):
        check = {}
        for el in edges:
            if el[0] in check:
                return el[0]
            else:
                check[el[0]] = 1
            if el[1] in check:
                return el[1]
            else:
                check[el[1]] = 1

        