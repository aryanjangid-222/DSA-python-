class Solution(object):
    def completePrime(self, num):
        def is_prime(n):
            for i in range(2,int(n**0.5)+1):
                if n % i == 0:
                    return False
            return True
        if num == 1:
            return False
        if is_prime(num):
            for i in range(1,len(str(num))):
                n1 = int(str(num)[0:i])
                n2 = int(str(num)[i:])
                if n1 == 1 or n2 == 1:
                    return False
                if is_prime(n1) == False:
                    return False
                if is_prime(n2) == False:
                    return False
            return True
        return False

        