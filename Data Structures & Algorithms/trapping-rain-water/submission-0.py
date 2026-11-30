class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        stack = []
        height_stack = []
        i = 0
        start_wall = {"height": 0, "idx": 0}
        last_wall = {"height": 0, "idx": 0}

        while i < len(height):
            if height[i] > 0 and start_wall["height"] == 0: # first wall
                start_wall["height"] = height[i]
                start_wall["idx"] = i
            elif height[i] == 0 and start_wall["height"] > 0: # all water
                stack.append(start_wall["height"])
            elif height[i] > 0 and start_wall["height"] > 0: # not first wall, not water
                # wall is as tall or taller than previous
                if height[i] >= start_wall["height"]:
                    total += sum(stack)
                    stack = []
                    start_wall["height"] = height[i]
                    start_wall["idx"] = i
                    last_wall["height"] = height[i]
                    last_wall["idx"] = i
                # wall is shorter than previous
                else:
                    stack.append(start_wall["height"] - height[i])
                    last_wall["height"] = height[i]
                    last_wall["idx"] = i
            i += 1
        total += sum(stack)
        stack = []
        right_max = 0
        for j in range(len(height) - 1, start_wall["idx"], -1):
            right_max = max(right_max, height[j])
            water_level = min(start_wall["height"], right_max)
            excess = start_wall["height"] - water_level
            total -= excess
        return total



      