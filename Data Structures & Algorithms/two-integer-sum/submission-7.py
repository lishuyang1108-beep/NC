class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # seen = {}
        # for i, n in enumerate(nums):
        #     if target-n in seen:
        #         return [seen[target-n], i]
        #     seen[n] = i 
        
        # comp = {}
        # for i, n in enumerate(nums):
        #     if n in comp:
        #         return [comp[n], i]
        #     comp[target-n] = i

        C = []
        for i, n in enumerate(nums):
            C.append([n, i])
        C.sort()
        i, j = 0, len(C)-1
        while i < j:
            if C[i][0] + C[j][0] == target:
                return [min(C[i][1], C[j][1]), max(C[i][1], C[j][1])]
            elif C[i][0] + C[j][0] < target:
                i = i + 1
            else:
                j = j - 1
        
        return []