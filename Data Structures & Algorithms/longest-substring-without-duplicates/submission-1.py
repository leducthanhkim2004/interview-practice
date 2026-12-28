class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lastSeen = set()
        left =0 
        res =-10000
        if s=="":
            return 0
        for r in range(len(s)):
            while s[r] in lastSeen:
                lastSeen.remove(s[left])
                left+=1
            lastSeen.add(s[r])
            res=max(res,r-left+1)
        return res
