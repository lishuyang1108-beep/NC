class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        res = defaultdict(int)
        for x in nums:
            res[x] += 1
            if res[x] > 1:
                return True
        return False                           