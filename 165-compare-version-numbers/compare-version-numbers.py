class Solution(object):
    def compareVersion(self, version1, version2):
        li1 = [int(el) for el in version1.split('.')]
        li2 = [int(el) for el in version2.split('.')]
        l1 = len(li1)
        l2 = len(li2)
        if l1 > l2:
            for i in range(l2,l1):
                li2.append(0)
        else:
            for i in range(l1,l2):
                li1.append(0)
        for i in range(len(li1)):
            if li1[i] > li2[i]:
                return 1
            elif li1[i] < li2[i]:
                return -1
        
        return 0        