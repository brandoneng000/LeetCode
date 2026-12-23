class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        a = ord('a')
        res = 0

        for i in range(n):
            c = ord(s[i]) - a
            res += (i - last[c]) * (n - i)
            last[c] = i

        return res

def main():
    sol = Solution()
    print(sol.appealSum(s = "abbca"))
    print(sol.appealSum(s = "code"))

if __name__ == '__main__':
    main()