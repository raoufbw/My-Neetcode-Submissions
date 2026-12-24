class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        rep = defaultdict(int)
        res = 0
        temp = 0

        for i in range(n):
            if s[i] in rep and i - rep[s[i]] <= temp:
                temp = i - rep[s[i]]
            else:
                temp += 1
            
            res = max(res,temp)
            rep[s[i]] = i
        
        return res