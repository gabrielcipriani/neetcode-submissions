from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        list_of_max = []
        q = deque()
        for i in range(len(nums)):
            while q and nums[i] > nums[q[-1]]:
                q.pop()
            q.append(i)

            # max slides out of window
            if q[0] <= i - k:
                q.popleft()

            # record max only when scanned at least k numbers
            if i >= k - 1:
                list_of_max.append(nums[q[0]])

        return list_of_max