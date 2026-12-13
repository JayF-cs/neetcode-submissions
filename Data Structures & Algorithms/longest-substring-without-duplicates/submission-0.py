class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        hs = set()

        best = 0
        l = r = 0

        for i in range(len(s)):
            while s[r] in hs:
                hs.remove(s[l])
                l += 1
            hs.add(s[r])
            best = max(best, r - l + 1)
            r += 1

        return best
                