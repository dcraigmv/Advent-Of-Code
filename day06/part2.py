#!/usr/bin/env python3

"""
    A solution to the relevant day's puzzle on https://adventofcode.com/
"""

__author__ = "Daniel Craig"
__copyright__ = "Copyright 2023"
__version__ = "1.0.0"
__maintainer__ = "Daniel Craig"
__status__ = "Development"

import math
import re

from common.base import Base

class Boat():
    def charge(self, charge: int, duration: int) -> int:
        return charge * (duration-charge)

class Puzzle(Base):
    records: dict = {}

    def solution(self):
        self.input = list(self.input)
        self.records = {int("".join(self.input[0][1:])): int("".join(self.input[1][1:]))}

        # only one race but still loop
        winning_charge_totals = []
        for time, distance in self.records.items():
            winning_charge = []
            midpoint = math.ceil(time/2)
            for i in range(0, midpoint):
                for charge_time in set([midpoint + i, midpoint - i]):
                    our_distance = charge_time * (time - charge_time)
                    if our_distance > distance:
                        winning_charge.append(charge_time)

            winning_charge_totals.append(len(winning_charge))

        return math.prod(winning_charge_totals)


if __name__ == "__main__":
    puzzle = Puzzle(map_function=lambda l:re.sub(r' +', ' ', l.strip()).split())
    print(puzzle.solution())
