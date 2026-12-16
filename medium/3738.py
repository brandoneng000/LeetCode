from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        if n < 3:
            return n

        prefix = [1] * n
        suffix = [1] * n
        res = 0

        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                prefix[i] = prefix[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suffix[i] = suffix[i + 1] + 1

        res = max(prefix[n - 2], suffix[1]) + 1

        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                res = max(res, prefix[i - 1] + suffix[i + 1] + 1)

            res = max(res, 1 + max(prefix[i - 1], suffix[i + 1]))

        return res

def main():
    sol = Solution()
    print(sol.longestSubarray([1,2,3,1,2]))
    print(sol.longestSubarray([2,2,2,2,2]))

if __name__ == '__main__':
    main()