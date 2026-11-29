class Solution:
    def maxArea(self, heights: List[int]) -> int:
        def area(a, b):
            return (b - a) * min(heights[a], heights[b])
            
        i = 0
        j = len(heights) - 1
        max_area = area(i, j)

        while i < j:
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
            if max_area < area(i, j):
                max_area = area(i, j)

        return max_area
