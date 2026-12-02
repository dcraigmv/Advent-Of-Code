#!/usr/bin/env python3

"""
    A solution to the relevant day's puzzle on https://adventofcode.com/
"""

__author__ = "Daniel Craig"
__copyright__ = "Copyright 2023"
__version__ = "1.0.0"
__maintainer__ = "Daniel Craig"
__status__ = "Development"

from dataclasses import dataclass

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

    def get_distance(self, instruction: str) -> int:
        index = self.current_waypoint_index
        distance = 0

        # special case we are already on a
        # waypoint with the same color, skip on
        if self.waypoints[index] == instruction:
            distance += 1
            index += 1

        while True:
            try:
                current_waypoint = self.waypoints[index]
            except IndexError:
                index = 0
                distance += 1
                current_waypoint = self.waypoints[index]


            if current_waypoint != instruction:
                distance += 1
                index += 1
            else:
                break

        return distance

    def swap_waypoint(self, input: str, first: int, second: int) -> str:
        list_input = list(input)
        list_input[first], list_input[second] = list_input[second], list_input[first]
        return "".join(list_input)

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
