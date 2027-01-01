class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        last_time = -1
        for pos, spd in sorted(zip(position, speed), reverse = True):
            time = (target - pos) / spd # time to finish
            if time > last_time: # no one ahead or too slow to catch up to leader 
                last_time = time  
                fleets += 1
        return fleets
            