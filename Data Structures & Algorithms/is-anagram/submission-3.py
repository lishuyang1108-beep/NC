# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         s1 = list(s)
#         s1.sort() #mlogm
#         t1 = list(t)
#         t1.sort() #nlogn
#         return s1 == t1
#         # space: m+n
from collections import defaultdict 
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        d = defaultdict(int)
        d1 = defaultdict(int)
        for se in s:
            d[se] += 1 #m
        for te in t:
            d1[te] += 1 #n
        return d == d1 #o(n)
        #space: o(1)
        