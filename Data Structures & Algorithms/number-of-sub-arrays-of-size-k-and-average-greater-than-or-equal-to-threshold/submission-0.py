class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l = 0
        window = deque()
        avg = 0
        res = 0

        for r in range(len(arr)):
            if r - l + 1 > k:
                window.popleft()
                l += 1
            window.append(arr[r])
            avg = sum(window) // len(window)         
            if r - l + 1 == k and avg >= threshold:
                res += 1
            


        return res