class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        # create window of 1, add item, 
            # if over target, take out left
            # save min len as r-l of current window

        l, r = 0, 0
        win = 0
        minwin = 100001

        while r < len(nums):
            win += nums[r]
                
            while win >= target:
                minwin = min(minwin, r - l + 1)

                win -= nums[l]
                l += 1

            r += 1
        return minwin if minwin != 100001 else 0