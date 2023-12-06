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
        self.records = dict(map(lambda i, j : (int(i), int(j)) , self.input[0][1:], self.input[1][1:]))

        # each race
        winning_charge_totals = []
        for time, distance in self.records.items():
            print(time)
            winning_charge = []
            midpoint = math.ceil(time/2)
            for i in range(0, midpoint):
                for charge_time in set([midpoint + i, midpoint - i]):
                    our_distance = charge_time * (time - charge_time)
                    if our_distance > distance:
                        winning_charge.append(charge_time)
                    print((charge_time, our_distance))

            winning_charge_totals.append(len(winning_charge))
        print(winning_charge_totals)

        return math.prod(winning_charge_totals)


if __name__ == "__main__":
    puzzle = Puzzle(map_function=lambda l:re.sub(r' +', ' ', l.strip()).split())
    print(puzzle.solution())
