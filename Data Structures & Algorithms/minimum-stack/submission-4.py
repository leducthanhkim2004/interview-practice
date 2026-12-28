class MinStack:

    def __init__(self):
        self.stack = [sys.maxsize] 
        self.minStack= [] 
    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minStack or val <= self.minStack[-1]:
            self.minStack.append(val)

    def pop(self) -> None:
        if not self.stack :
            return 

        popVal = self.stack[-1]
        self.stack.pop()
        if popVal == self.minStack[-1]:
            self.minStack.pop()
    def top(self) -> int:
        return self.stack[-1]
    def getMin(self) -> int:
        return self.minStack[-1]
