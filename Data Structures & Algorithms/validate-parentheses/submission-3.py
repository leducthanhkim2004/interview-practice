class Solution:
    def isValid(self, s: str) -> bool:
        stack =[]
        pairs = {
            "}": "{",
            "]": "[",
            ")": "("
        }
        for char in s:
            if char in "[({":
                stack.append(char)
            elif not stack or stack.pop()!= pairs[char]:
                return False
        print(stack)
        return len(stack)==0