class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return n
        
        nums.sort()
        res = 1
        temp = 1

        for i in range(1,n):
            if nums[i] - nums[i-1] <= 1:
                temp += max(nums[i]-nums[i-1],0)
            else:
                res = max(res, temp)
                temp = 1

        res = max(res, temp)
        return res
            