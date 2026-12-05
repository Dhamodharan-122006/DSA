class Solution:
    def sumBase(self, n: int, k: int) -> int:
        total = 0
        while n > 0:
            r = n % k
            q = n // k
            total += r
            n = q
        return total
            
        