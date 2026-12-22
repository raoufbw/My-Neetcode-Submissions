class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = []

        up = []
        up.append(nums[0])
        u = up[0]
        down = []
        down.append(nums[-1])
        d = down[0]
        for i in range(1,n):
            u = u*nums[i]
            up.append(u)
            d = d*nums[-i-1]
            down.append(d)

        res.append(down[-2])
        for i in range(1,n-1):
            res.append(up[i-1]*down[n-2-i])
        
        res.append(up[-2])
        return res