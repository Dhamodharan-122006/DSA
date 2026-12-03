class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        for row in matrix:
            mini = min(row)
            pos = row.index(mini)
            maxi = 0
            for i in range(len(matrix)):
                maxi = max(matrix[i][pos],maxi)
            if mini == maxi:
                return [mini]
        return []
        


        