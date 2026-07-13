class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        for a in range(len(s)):
            charset=set()
            for b in range(a,len(s)):
                if s[b] in charset:
                    break
                charset.add(s[b])
            res=max(res,len(charset))
        return res
            
            

        