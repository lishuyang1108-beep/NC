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

        C = []
        for n in nums:
            C.append(n)
        C.sort()
        i, j = 0, len(C)-1
        if C[i] + C[j] == target:
            return [i, j]
        elif C[i] + C[j] < target:
            i = i + 1
        else:
            j = j - 1
        
