from typing import List

class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        INF = 10 ** 33
        cur_time = 0
        res = INF
        res_time = 0

        for index, time in events:
            press = time - cur_time

            if press > res_time:
                res = index
                res_time = press
            elif press == res_time and index < res:
                res = index

            cur_time = time

        return res


def main():
    sol = Solution()
    print(sol.buttonWithLongestTime([[5,4],[20,14]]))
    print(sol.buttonWithLongestTime([[1,2],[2,5],[3,9],[1,15]]))
    print(sol.buttonWithLongestTime([[10,5],[1,7]]))

if __name__ == '__main__':
    main()