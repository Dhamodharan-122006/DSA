class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        dic = defaultdict(int)
        for i in range(len(nums1)):
            num = nums1[i]
            k = num[0]
            v = num[1]
            dic[k] = v
        for j in range(len(nums2)):
            n = nums2[j]
            if n[0] in dic:
                dic[n[0]] += n[1]
            else:
                dic[n[0]] = n[1]
        print(dic)
        answer = []
        for key,value in dic.items():
            answer.append([key,value])
        answer.sort()
        return answer        