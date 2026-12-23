from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        res = 0
        cnt = Counter(s)
        diff_chars = len(cnt)

        for c, freq in reversed(cnt.most_common()):
            if diff_chars <= k:
                break

            diff_chars -= 1
            res += freq

        return res

def main():
    sol = Solution()
    print(sol.minDeletion(s = "abc", k = 2))
    print(sol.minDeletion(s = "aabb", k = 2))
    print(sol.minDeletion(s = "yyyzz", k = 1))

if __name__ == '__main__':
    main()