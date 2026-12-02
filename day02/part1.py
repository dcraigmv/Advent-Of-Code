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

class Puzzle(Base):
    current_waypoint_index: int = 0

    @property
    def waypoints(self) -> list[str]:
        return list("roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv")

    @property
    def current_waypoint(self) -> int:
        # fetch the current waypoint looping off
        # the end of the array back to the start
        try:
            return self.waypoints[self.current_waypoint_index]
        except IndexError:
            self.current_waypoint_index = 0
            return self.waypoints[self.current_waypoint_index]

    @property
    def solution(self):
        input = list(self.input)[0]

        distance = 0
        for instruction in input:
            # special case we are already on a
            # waypoint with the same color, skip on
            if self.current_waypoint == instruction:
                distance += 1
                self.current_waypoint_index += 1

            # spool forward calculating the distance
            while (current_waypoint := self.current_waypoint) != instruction:
                distance += 1
                self.current_waypoint_index += 1

        return distance

if __name__ == "__main__":
    puzzle = Puzzle()
    print(puzzle.solution)
