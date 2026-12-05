class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for c in s:
            if not stack:
                stack.append(c)
            elif stack[-1] == 'a' and c == 'z':
                stack.pop()
            elif stack[-1] == 'z' and c == 'a':
                stack.pop()
            elif abs(ord(stack[-1]) - ord(c)) == 1:
                stack.pop()
            else:
                stack.append(c)

        return ''.join(stack)


def main():
    sol = Solution()
    print(sol.resultingString("abc"))
    print(sol.resultingString("adcb"))
    print(sol.resultingString("zadb"))

if __name__ == '__main__':
    main()