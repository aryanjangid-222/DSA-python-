class Solution(object):
    def generateMatrix(self, n):
        res = [[0 for _ in range(n)] for _ in range(n)]
        r = 0
        d = 0
        l = n - 1
        u = n - 1
        a = 1
        i = 0
        while True:
            for j in range(r,l+1):
                res[i][j] = a
                a += 1
            if a > n * n:
                return res
            d += 1
            for i in range(d,l+1):
                res[i][j] = a
                a += 1
            l -= 1
            for j in range(l,r-1,-1):
                res[i][j] = a
                a += 1
            if a > n * n:
                return res
            u -= 1
            for i in range(u,r,-1):
                res[i][j] = a
                a += 1
            r += 1
        return res