class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        dic = Counter(nums)
        print(dic)
        maxi = max(dic.values())
        print(maxi)
        s = 0
        for k,v in dic.items():
            if maxi == v:
                s += v
        return s