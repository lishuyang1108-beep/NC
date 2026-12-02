class Solution:
    # def longestPalindrome(self, s: str) -> str:
    #     res = ""
    #     resLen = 0

    #     def isPalindrome(x):
    #         l, r = 0, len(x) - 1
    #         while l <= r:
    #             if x[l] == x[r]:
    #                 l += 1
    #                 r -= 1
    #             else:
    #                 return False
    #         return True
            

    #     for i in range(len(s)):
    #         for j in range(i, len(s)):
                
    #             if isPalindrome(s[i:j+1]):
    #                 if j-i+1 > resLen:
    #                     resLen = j-i+1
    #                     res = s[i:j+1]
    #     return res
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLen = 0

        for i in range(len(s)):
            l, r = i, i
            while l>=0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resLen:
                    resLen = r - l + 1
                    res = s[l:r+1]
                l -= 1
                r += 1
            l, r = i, i+ 1
            while l>=0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resLen:
                    resLen = r - l + 1
                    res = s[l:r+1]
                l -= 1
                r += 1
        return res
