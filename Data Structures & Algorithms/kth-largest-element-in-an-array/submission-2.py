import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums) ## o(n)
        while len(nums) > k:
            heapq.heappop(nums) ##o(logn)
        return nums[0]
        
