class Solution:
    def deleteGreatestValue(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        n = cols
        ct = 0
        answer = []
        for row in grid:
            row.sort()
            answer.append(row)
        s = 0
        last = -1
        while ct < n:
            maxi = 0
            for i in range(len(answer)):
                row = answer[i]
                maxi = max(row[last],maxi)
            s += maxi
            last = last - 1
            ct += 1
        return s
            


        