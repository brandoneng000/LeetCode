from typing import List

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = set()

        for light in bulbs:
            if light in res:
                res.discard(light)
            else:
                res.add(light)

        return list(sorted(res))

def main():
    sol = Solution()
    print(sol.toggleLightBulbs([10,30,20,10]))
    print(sol.toggleLightBulbs([100,100]))

if __name__ == '__main__':
    main()