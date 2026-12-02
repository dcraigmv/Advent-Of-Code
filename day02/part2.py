#!/usr/bin/env python3

"""
    A solution to the relevant day's puzzle on https://adventofcode.com/
"""

__author__ = "Daniel Craig"
__copyright__ = "Copyright 2023"
__version__ = "1.0.0"
__maintainer__ = "Daniel Craig"
__status__ = "Development"

from common.base import Base
from waypoints import Waypoints

class Puzzle(Base, Waypoints):
    @property
    def solution(self):
        input = list(self.input)[0]

        # rearange input
        for i in range(0, len(input)):

            # compute distances to remaining waypoints
            distances = {}
            for j in range(i, len(input)):
                distances[j] = self.get_distance(input[j])

            # find the furthest waypoint
            sorted_distance = sorted(distances.items(), key=lambda x: x[1], reverse=True)
            furthest = sorted_distance[0]

            # swap the current waypoint with the furthest
            input = self.swap_waypoint(input, i, furthest[0])

        total_distance = 0
        for instruction in input:
            # get the distance then move there
            distance = self.get_distance(instruction)
            self.move_by(distance)
            total_distance += distance

        return total_distance

if __name__ == "__main__":
    puzzle = Puzzle()
    print(puzzle.solution)
