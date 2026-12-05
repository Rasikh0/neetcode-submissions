class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Part 1: different lengths can't be anagrams
        if len(s) != len(t):
            return False

        # Part 2: count each letter in s
        count_s = {}
        for c in s:
            count_s[c] = count_s.get(c, 0) + 1

        # Part 3: count each letter in t
        count_t = {}
        for c in t:
            count_t[c] = count_t.get(c, 0) + 1

        # Part 4: does every letter have the same count?
        return count_s == count_t