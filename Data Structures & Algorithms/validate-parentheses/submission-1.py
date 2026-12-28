class Solution:
    def isValid(self, s: str) -> bool:
        stack =[]
        for char in s:
            if char =='{' or char=="[" or char=='(':
                stack.append(char)
            elif not stack:
                return False
            elif char == "}" or char =="]" or char ==")":
                if char == "}" and stack.pop() != "{":
                    return False
                elif char == "]" and stack.pop() != "[":
                    return False  
                elif char == ")" and stack.pop() != "(":
                    return False 
            else: stack.pop()
        print(stack)
        return len(stack)==0