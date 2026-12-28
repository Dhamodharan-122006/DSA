class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        ct = 0
        s = 0
        l = 0
        for r in range(len(arr)):
            s += arr[r]
            if r-l+1 > k:
                s -= arr[l]
                l += 1
            if r-l+1 == k:
                avg = s/k
                if avg >= threshold:
                    ct += 1
        return ct

        