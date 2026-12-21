class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort() # -4, -1, -1, 0, 1, 2 
        res = set()

        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break
            l = i + 1
            r = len(nums) - 1
            while l < r:
                curr_sum = nums[i] + nums[l] + nums[r]
                if curr_sum < 0:
                    l += 1
                elif curr_sum > 0:
                    r -= 1
                else:
                    res.add((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1
                    
            
        arr = []

        for triplet in res:
            arr.append(triplet)
        
        return arr 


