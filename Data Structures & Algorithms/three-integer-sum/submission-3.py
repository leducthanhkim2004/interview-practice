class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=list()
        seen=set()
        for index in range(len(nums)-2):
            left,right =index+1 ,len(nums)-1
            if nums[index]>0:
                break
            while left<right:
                three_sum = nums[index]+nums[left]+nums[right]
                if three_sum<0:
                    left+=1
                elif three_sum>0:
                    right-=1
                else:
                    triplet = tuple(sorted((nums[index], nums[left], nums[right])))
                    if triplet not in seen:
                        seen.add(triplet)
                        res.append(list(triplet))
                    left += 1
                    right -= 1

        print(f"result list {res}")
        return res