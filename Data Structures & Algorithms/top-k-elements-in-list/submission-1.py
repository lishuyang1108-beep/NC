class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_dict = {}
        for num in nums:
            if num not in num_dict:
                num_dict[num] = 1
            else:
                num_dict[num] += 1
        
        sorted_items = sorted(num_dict.items(), key = lambda x: x[1], reverse = True)
        # output for sorted_items [(3, 3),(2, 2),(1, 1)]
        res = []
        for i in range(k):
            res.append(sorted_items[i][0])
        
        return res
            
