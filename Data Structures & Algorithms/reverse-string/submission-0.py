class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        def swapchar(left, right):
            temp = s[left]
            s[left] = s[right]
            s[right] = temp

        left, right = 0, len(s) - 1
        mid = (left + right) // 2
        while left <= mid <= right:
            swapchar(left,right=right)
            left +=1
            right -=1