class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        res = defaultdict(int)
        for x in nums:
            res[x] += 1
            if res[x] > 1:
                return True
        return False                           


# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
#         seen = set()
#         for num in nums:
#             if num in seen:
#                 return True
#             seen.add(num)
#         return False