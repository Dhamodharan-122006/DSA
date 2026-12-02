class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        nums = [a,b]
        ct = 0
        for i in range(1,max(nums)+1):
            if a % i == 0 and b % i == 0:
                ct += 1
        return ct
        