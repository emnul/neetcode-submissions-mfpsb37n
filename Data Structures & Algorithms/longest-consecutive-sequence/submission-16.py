class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mp = collections.defaultdict(int)
        res = 0
        
        for num in nums:
            if not mp[num]:
                mp[num] = mp[num + 1] + mp[num - 1] + 1
                # update left bound
                mp[num - mp[num - 1]] = mp[num]
                mp[num + mp[num + 1]] = mp[num]
                res = max(mp[num], res)
        
        return res