class Solution(object):
    def threeSum(self, nums):
        pos = []
        neg = []
        zeroes = []
        for num in nums:
            if num > 0:
                pos.append(num)
            elif num < 0:
                neg.append(num)
            else:
                zeroes.append(num)
        n = set(neg)
        p = set(pos)
        res = set()

        if len(zeroes) >= 3:
            res.add((0, 0, 0))
        
        if zeroes:
            for num in p:
                target = -num
                if target in n:
                    res.add((target, 0, num))
        
        for i in range(len(pos)):
            for j in range(i+1, len(pos)):
                target = -(pos[i]+pos[j])
                if target in n:
                    res.add(tuple(sorted([pos[i], pos[j], target])))
        
        for i in range(len(neg)):
            for j in range(i+1, len(neg)):
                target = -(neg[i]+neg[j])
                if target in p:
                    res.add(tuple(sorted([neg[i], neg[j], target])))
        
        return [list(x) for x in res]


        