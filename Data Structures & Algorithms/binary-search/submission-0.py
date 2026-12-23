import math

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # math.floor(x)
        low = 0
        high = len(nums) - 1
        guess = None
        while nums and low != high:
            print("currently low:", low, " high:", high)
            guess = math.floor((high + low) / 2)
            print(guess)
            if nums[guess] < target:
                low = guess + 1
                if low == len(nums):
                    return -1
            elif nums[guess] > target:
                high = guess - 1
                if high < 0:
                    return -1
            else:
                return guess

        return -1 if nums[low] != target else low