class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # i, j = 0, len(numbers)-1
        # while i < j:
        #     if numbers[i] + numbers[j] == target:
        #         return [i+1, j+1]
        #     elif numbers[i] + numbers[j] < target:
        #         i += 1
        #     else:
        #         j -= 1

        # return []

    #binary search
        for i in range(len(numbers)):
            res = target-numbers[i]
            s = i+ 1
            t = len(numbers)-1
            while s<= t:
                mid = (s+t)//2
                if numbers[mid] == res:
                    return [i+1, mid+1] 
                elif numbers[mid] < res:
                    s = mid+1
                else:
                    t = mid - 1
        return []


    