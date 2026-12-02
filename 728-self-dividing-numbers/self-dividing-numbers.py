class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        res = []
        for i in range(left,right+1):
            number = str(i)
            ct = 0
            for j in range(len(number)):
                if '0' not in number:
                    if int(number) % int(number[j]) == 0:
                        ct += 1
            if ct == len(number):
                res.append(int(number))
        return res


        