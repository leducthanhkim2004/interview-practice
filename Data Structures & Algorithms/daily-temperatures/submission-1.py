class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0] * len(temperatures)
        for right in range(len(temperatures) - 1, -1, -1):
            while stack and temperatures[stack[-1]] <= temperatures[right]:
                stack.pop()
            if stack:
                ans[right]= stack[-1]-right
            stack.append(right)
        return ans
