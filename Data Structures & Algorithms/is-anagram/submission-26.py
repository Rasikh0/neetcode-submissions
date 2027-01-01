class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False
        
        count_t = {}
        for c in t:
            count_t[c] = count_t.get(c, 0) + 1
        
        count_s = {}
        for c in s:
            count_s[c] = count_s.get(c, 0) + 1
        
        return count_t == count_s
        