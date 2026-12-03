#!/usr/bin/env python3

"""
    A solution to the relevant day's puzzle on https://adventofcode.com/
"""

__author__ = "Daniel Craig"
__copyright__ = "Copyright 2023"
__version__ = "1.0.0"
__maintainer__ = "Daniel Craig"
__status__ = "Development"

import logging
from common.base import Base
from map import Map

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class Puzzle(Base):
    @property
    def solution(self):
        map = Map(map = list(self.input))
        logger.debug(f"Map:\n{map}")

        squares = 0

        # find each tree as a starting point
        # the search space could prob be trimmed down
        for row in range(len(map.map)-1):
            for col in range(len(map.map[row])-1):
                tree = map.tree(col, row)
                if tree:
                    # total up normal squares and rotational squares
                    squares += tree.in_squares + tree.in_rot_squares

        return squares


if __name__ == "__main__":
    puzzle = Puzzle(map_function=lambda l: list(l.strip()))
    print(puzzle.solution)
