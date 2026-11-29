class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # T: O(n log n)
        # S: O(n)
        cars = [(position[i], speed[i]) for i in range(len(position))]
        cars.sort(reverse=True)
        fleets = len(cars)
        prevTime = (target - cars[0][0]) / cars[0][1]

        for position, speed in cars[1:]:
            currTime = (target - position) / speed

            if prevTime >= currTime:
                fleets -= 1
            else:
                prevTime = currTime
        return fleets
