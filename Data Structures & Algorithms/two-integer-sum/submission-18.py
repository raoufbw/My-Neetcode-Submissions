class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        hash = defaultdict(int)
        for i in range(n):
            diff = target - nums[i]

            if diff in hash:
                return [hash[diff],i]
            
            else:
                hash[nums[i]] = i
