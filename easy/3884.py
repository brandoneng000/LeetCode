class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        left = 0
        right = n - 1

        while left <= right:
            if s[left] == s[right]:
                return left

            left += 1
            right -= 1

        return -1

def main():
    sol = Solution()
    print(sol.firstMatchingIndex("abcacbd"))
    print(sol.firstMatchingIndex("abc"))
    print(sol.firstMatchingIndex("abcdab"))

if __name__ == '__main__':
    main()