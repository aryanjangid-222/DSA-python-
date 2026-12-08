class Solution(object):
    def spiralOrder(self, matrix):
        res = []
        t = len(matrix)*len(matrix[0])
        n = len(matrix)
        m = len(matrix[0])
        l = n * m
        r = 0
        d = 0
        l = m-1
        u = n-1
        i = 0
        for k in range(10):
            if len(res) >= t:
                break
            for j in range(r,m):
                res.append(matrix[i][j])
            d += 1
            m -= 1
            for i in range(d,n):
                res.append(matrix[i][j])
            l -= 1
            n -= 1
            for j in range(l,r-1,-1):
                res.append(matrix[i][j])
            u -= 1
            for i in range(u,d-1,-1):
                res.append(matrix[i][j])
            r += 1
        return res[:t]