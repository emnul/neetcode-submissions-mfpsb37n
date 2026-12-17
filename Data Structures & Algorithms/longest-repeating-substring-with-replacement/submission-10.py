class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        length, l = 0,0
        maxFreq = 0
        counts = collections.defaultdict(int)

        for r in range(len(s)):
            counts[s[r]] += 1
            maxFreq = max(maxFreq, counts[s[r]])
            while r - l + 1 - maxFreq > k:
                counts[s[l]] -= 1
                l += 1

            length = max(length, r - l + 1)
        
        return length