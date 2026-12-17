class Solution(object):
    def multiply(self, num1, num2):
        if num1 == '0' or num2 == '0':
            return '0'
        l1 = len(num1)
        l2 = len(num2)
        res = [0] * (l1+l2)
        ind = l1 + l2
        for i in range(l2-1,-1,-1):
            for j in range(l1-1,-1,-1):
                num = int(num2[i])*int(num1[j])
                sum_ = num + res[i + j + 1]
                res[i + j + 1] = sum_ % 10
                res[i + j] += sum_ // 10
        pro = ""
        for el in res:
            pro += str(el)
        while pro[0] == "0":
            pro = pro.replace("0" , "" , 1)
        return pro 