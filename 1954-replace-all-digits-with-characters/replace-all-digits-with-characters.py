class Solution(object):
    def replaceDigits(self, s):
        alpha = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
        res = ""
        pre = s[0]
        l = len(s)
        for i in range(1,l):
            if s[i] in [str(el) for el in range(10)]:
                res += pre + alpha[alpha.index(pre) + int(s[i])]
                pre = ''
            else:
                res += pre
                pre = s[i]
        
        return res + pre