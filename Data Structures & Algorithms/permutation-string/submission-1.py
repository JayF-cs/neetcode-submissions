class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False

        s1_dict = {}
        wind = {}

        for ch in s1:
            s1_dict[ch] = s1_dict.get(ch, 0) + 1

        for i in range(len(s1)):
            wind[s2[i]] = wind.get(s2[i], 0) + 1
    
        if s1_dict == wind:
            return True

        for i in range(len(s1), len(s2)):
            wind[s2[i]] = wind.get(s2[i], 0) + 1
            rem = s2[i - len(s1)]
            wind[rem] -= 1
            if wind[rem] == 0:
                del wind[rem]
            if s1_dict == wind:
                return True

        return False            