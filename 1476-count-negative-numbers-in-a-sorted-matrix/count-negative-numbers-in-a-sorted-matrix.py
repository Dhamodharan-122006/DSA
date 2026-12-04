class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        ct = 0
        for i in grid:
            row = i
            for j in range(len(row)):
                if row[j] < 0:
                    ct += 1
        return ct
        