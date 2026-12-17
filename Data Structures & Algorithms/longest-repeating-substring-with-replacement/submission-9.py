class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        length, l = 0,0
        counts = collections.defaultdict(int) # char -> # occurances

        for r in range(len(s)):
            counts[s[r]] += 1
            while r - l + 1 - max(counts.values()) > k:
                counts[s[l]] -= 1
                l += 1
            
            length = max(length, r - l + 1)
        
        return length