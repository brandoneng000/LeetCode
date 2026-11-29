from typing import List

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        def find(i):
            while parent[i] != i:
                parent[i] = i = parent[parent[i]]
            return i

        parent = list(range(n))
        res = []

        for u, v in requests:
            u, v = find(u), find(v)
            ok = all({find(x), find(y)} != {u, v} for x, y in restrictions)
            if ok:
                parent[v] = u
            res.append(ok)

        return res

def main():
    sol = Solution()
    print(sol.friendRequests(n = 3, restrictions = [[0,1]], requests = [[0,2],[2,1]]))
    print(sol.friendRequests(n = 3, restrictions = [[0,1]], requests = [[1,2],[0,2]]))
    print(sol.friendRequests(n = 5, restrictions = [[0,1],[1,2],[2,3]], requests = [[0,4],[1,2],[3,1],[3,4]]))

if __name__ == '__main__':
    main()