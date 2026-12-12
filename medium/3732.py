from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max3 = max2 = max1 = 0

        for num in nums:
            num = abs(num)

            if num > max1:
                max3 = max2
                max2 = max1
                max1 = num
            elif num > max2:
                max3 = max2
                max2 = num
            elif num > max3:
                max3 = num

        return max1 * max2 * 100000
            
        
def main():
    sol = Solution()
    print(sol.maxProduct([-5,7,0]))
    print(sol.maxProduct([-4,-2,-1,-3]))
    print(sol.maxProduct([0,10,0]))

if __name__ == '__main__':
    main()