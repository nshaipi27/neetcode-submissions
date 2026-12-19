class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix_prod = 1

        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i - 1]
    

        for i in range(len(nums)-2, -1, -1):
            suffix_prod *= nums[i+1]
            prefix[i] *= suffix_prod
        return prefix