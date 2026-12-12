class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        s_hm = {}

        for ch in s:
            s_hm[ch] = s_hm.get(ch, 0) + 1

        for ch in t:
            if ch not in s_hm:
                return False

            s_hm[ch] -= 1

            if s_hm[ch] < 0:
                return False
        
        for val in s_hm.values():
            if val != 0:
                print("returns")
                return False

        return True