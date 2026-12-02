class Solution:
    def numDecodings(self, s: str, memo={}) -> int:
        if s in memo:
            return memo[s]
        if not s:
            return 1
        if s[0] == "0":
            memo[s] = 0
            return 0
        if len(s) == 1:
            memo[s] = 1
            return 1
        if len(s) == 2:
            res = 0
            if s[0] != '0':
                if s[1] != '0': res += 1
                if 10 <= int(s) <= 26: res += 1
            memo[s] = res
            return res
        
        t1 = self.numDecodings(s[1:], memo)
        t2 = 0
        if 10 <= int(s[0:2]) <= 26:
            t2 = self.numDecodings(s[2:], memo)
        
        memo[s] = t1 + t2
        return memo[s]