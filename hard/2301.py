from typing import List
from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        mapping = defaultdict(set)

        for old, new in mappings:
            mapping[old].add(new)

        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mapping[sub[j]]:
                    break

                if j == m - 1:
                    return True

        return False

        
def main():
    sol = Solution()
    print(sol.matchReplacement(s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]))
    print(sol.matchReplacement(s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]))
    print(sol.matchReplacement(s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]))

if __name__ == '__main__':
    main()