class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        a = b = -1

        for c in s:
            nb = t.find(c, b + 1)
            b = min(a + 1, m if nb == -1 else nb)

            na = t.find(c, a + 1)
            a = m if na == -1 else na

            if b >= m:
                return False

        return True

    # def canMakeSubsequence(self, s: str, t: str) -> bool:
    #     n, m = len(s), len(t)

    #     for i in range(n):
    #         index = 0

    #         for j in range(m):
    #             if t[j] == s[index]:
    #                 index += 1
    #             elif index == i:
    #                 index += 1

    #             if index >= n:
    #                 return True

    #     return False

def main():
    sol = Solution()
    print(sol.canMakeSubsequence(s = "cat", t = "chat"))
    print(sol.canMakeSubsequence(s = "plane", t = "apple"))

if __name__ == '__main__':
    main()