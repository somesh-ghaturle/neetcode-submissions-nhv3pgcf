from functools import reduce
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        return [reduce(lambda x, y: x * y, nums[:i] + nums[i+1:], 1) for i in range(len(nums))]