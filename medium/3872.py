from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        pre = [[1, 0] for _ in range(n)]
        res = 1

        for i in range(1, n):
            diff = nums[i] - nums[i - 1]

            if pre[i - 1][1] == diff:
                pre[i] = [pre[i - 1][0] + 1, diff]
            else:
                pre[i] = [2, diff]

            res = max(res, pre[i][0])

        if res == n:
            return res

        res += 1
        suf = [[1, 0] for _ in range(n)]

        for i in range(n - 2, -1, -1):
            diff = nums[i + 1] - nums[i]

            if suf[i + 1][1] == diff:
                suf[i] = [suf[i + 1][0] + 1, diff]
            else:
                suf[i] = [2, diff]

        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]

            if diff % 2 != 0:
                continue

            diff = diff // 2

            if pre[i - 1][1] == diff:
                res = max(res, pre[i - 1][0] + 2)

            if suf[i + 1][1] == diff:
                res = max(res, suf[i + 1][0] + 2)

            if pre[i - 1][1] == diff and suf[i + 1][1] == diff:
                res = max(res, pre[i - 1][0] + suf[i + 1][0] + 1)

        return res
        

def main():
    sol = Solution()
    print(sol.longestArithmetic([9,7,5,10,1]))
    print(sol.longestArithmetic([1,2,6,7]))

if __name__ == '__main__':
    main()