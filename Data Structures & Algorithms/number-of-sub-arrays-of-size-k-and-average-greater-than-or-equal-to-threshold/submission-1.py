class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l = 0
        curSum = 0
        res = 0

        for r in range(len(arr)):
            if r - l + 1 > k:
                curSum -= arr[l]
                l += 1
            curSum += arr[r] 
            avg = curSum // (r - l + 1)      
            if r - l + 1 == k and avg >= threshold:
                res += 1
            


        return res