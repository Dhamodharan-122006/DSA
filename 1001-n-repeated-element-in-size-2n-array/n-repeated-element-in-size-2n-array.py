class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        dic = Counter(nums)
        maxi = max(dic.values())
        for k,v in dic.items():
            if maxi == v:
                return k
        