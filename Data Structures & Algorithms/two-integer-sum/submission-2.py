class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            if target-n in seen:
                return [seen[target-n], i]
            seen[n] = i 
        
        # comp = {}
        # for i, n in enumerate(nums):
        #     if n in comp:
        #         return [comp[n], i]
        #     comp[target-n] = i
