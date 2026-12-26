class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums= set(nums)
        longest = 0
        for num in nums:
            if num -1 not in nums:
                distance =0 
                while num+ distance in nums:
                    distance+=1
                longest = max(longest,distance)
        return longest