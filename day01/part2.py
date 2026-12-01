#!/usr/bin/env python3

"""
    A solution to the relevant day's puzzle on https://adventofcode.com/
"""

__author__ = "Daniel Craig"
__copyright__ = "Copyright 2023"
__version__ = "1.0.0"
__maintainer__ = "Daniel Craig"
__status__ = "Development"

from math import prod

from common.base import Base


class Puzzle(Base):
    @property
    def solution(self):

        frequency = {}
        for i in self.input:
            frequency[i] = frequency.get(i, 0) + 1

        sorted_frequency = sorted(frequency.items(), key=lambda x: x[1], reverse=False)

        top_3 = {k:v for k,v in sorted_frequency[:3]}
        return prod(top_3.keys())


if __name__ == "__main__":
    puzzle = Puzzle(map_function=int)
    print(puzzle.solution)
