class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums.sort()
        freqs = dict()
        for num in nums:
            if num not in freqs:
                freqs.setdefault(num,1)
            else:
                freqs[num]=freqs[num]+1
        buckets = [[]for _ in range(len(nums)+1)]
        # push element in buckets
        for val,freq in freqs.items():
            buckets[freq].append(val)
        res =[]
        for element in range(len(nums),0,-1):
            for num in buckets[element]:
                res.append(num)
                if len(res) == k:
                    return res
        return res