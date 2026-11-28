class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        found = []
        for i in range(len(nums)):
            # avoid repeating number if already checked
            if i > 0 and nums[i] == nums[i-1]:
                continue
            needed = 0 - nums[i]
            j = i + 1
            k = len(nums) - 1
            while j < k:
                summed = nums[j] + nums[k]
                if summed == needed:
                    found.append([nums[i], nums[j], nums[k]])
                    old_j = j
                    old_k = k
                    while j < k and nums[j] == nums[old_j]:
                        j += 1
                    while j < k and nums[k] == nums[old_k]:
                        k -= 1
                elif summed < needed:
                    j += 1
                else:
                    k -= 1

        return found