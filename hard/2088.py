from typing import List

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        f = [[0] * n for _ in range(m)]
        res = 0

        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 0:
                    f[i][j] = -1
                elif i == m - 1 or j == 0 or j == n - 1:
                    f[i][j] = 0
                else:
                    f[i][j] = (
                        min(f[i + 1][j - 1], f[i + 1][j], f[i + 1][j + 1]) + 1
                    )
                    res += f[i][j]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    f[i][j] = -1
                elif i == 0 or j == 0 or j == n - 1:
                    f[i][j] = 0
                else:
                    f[i][j] = (
                        min(f[i - 1][j - 1], f[i - 1][j], f[i - 1][j + 1]) + 1
                    )
                    res += f[i][j]

        return res

def main():
    sol = Solution()
    print(sol.countPyramids([[0,1,1,0],[1,1,1,1]]))
    print(sol.countPyramids([[1,1,1],[1,1,1]]))
    print(sol.countPyramids([[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]))

if __name__ == '__main__':
    main()