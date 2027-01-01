class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        waiting = []
        right_bounds = [len(heights)] * len(heights)
        left_bounds = [-1] * len(heights)

        for i in range(len(heights)):
            while waiting and heights[i] < heights[waiting[-1]]:
                last_waiting = waiting.pop()
                right_bounds[last_waiting] = i
            waiting.append(i)

        waiting = []
        for i in reversed(range(len(heights))):
            while waiting and heights[i] < heights[waiting[-1]]:
                last_waiting = waiting.pop()
                left_bounds[last_waiting] = i
            waiting.append(i)

        for h, rb, lb in zip(heights, right_bounds, left_bounds):
            # e.g. H: [1,2,3], RB: [3, 3, 3], LB: [-1, 0, 1]
            # Area: [3, 4, 3]
            max_area = max(max_area, h * (rb - lb - 1))

        return max_area