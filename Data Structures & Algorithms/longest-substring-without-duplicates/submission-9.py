class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length, l = 0,0
        substr = set()
        for r in range(len(s)):
            if s[r] not in substr:
                substr.add(s[r])
                length = max(length, len(substr))
            else:
                while s[r] in substr:
                    substr.remove(s[l])
                    l += 1
                substr.add(s[r])
        return length