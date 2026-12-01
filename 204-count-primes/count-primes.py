class Solution(object):
    def countPrimes(self, n):
        if n <= 2:
            return 0
        check = [False] * n
        for i in range(2,int(n ** 0.5) + 1):
            if check[i]:
                continue
            for j in range(i*i,n,i):
                check[j] = True
            
        return check.count(False) - 2