class Solution:
    def countSeniors(self, details: List[str]) -> int:
        ct = 0
        for i in range(len(details)):
            passenger = details[i]
            if (int(passenger[11:13])) > 60:
                ct+=1
        return ct
        