class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack =[]
        for token in tokens:
            if token in "+-*/" and stack:
                first_val = int(stack.pop())
                second_val= int(stack.pop())
                if token == '+':
                    result = first_val+ second_val
                    stack.append(result)
                elif token =='-':
                    result = second_val-first_val
                    stack.append(result)
                elif token =='*':
                    result = first_val * second_val
                    stack.append(result)
                elif token =='/':
                    if first_val == 0:
                        raise ZeroDivisionError("Devision by zero")
                    result = int(second_val/first_val)
                    stack.append(result)
            else: 
                stack.append(int(token))
        return stack.pop()