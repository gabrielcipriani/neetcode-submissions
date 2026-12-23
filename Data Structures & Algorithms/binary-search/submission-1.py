class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        # if target exists, it is between low and  high
        while nums and low <= high:
            guess = (high + low) // 2
            if nums[guess] < target:
                low = guess + 1
            elif nums[guess] > target:
                high = guess - 1
            else:
                return guess

        return -1