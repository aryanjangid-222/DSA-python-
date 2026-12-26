class Solution(object):
    def toggleLightBulbs(self, bulbs):
        check = {}
        res = []
        for el in bulbs:
            if el in check:
                check[el] += 1
            else:
                check[el] = 1
        for key,value in check.items():
            if value % 2:
                res.append(key)
        return sorted(res)
                