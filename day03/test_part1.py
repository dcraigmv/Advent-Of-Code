import pytest
from part1 import Puzzle

inputs = [
    """#...#
.....
.....
.....
#...#""",
    """.#..#
.....
.....
.#..#
.....""",
    """.....
.....
.##..
.##..
.....""",
    """#.###
.##.#
##.##
.#.#.
.##.#""",


    """#..#
.##.
.##.
#..#""",
    """#...#
.....
..#.#
.....
#.#.#""",
    """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
    """.##..
.##.#
.....
#.##.
..##.""",



    """#.#.#
.....
#.#.#
.....
#.#.#""",


    """#####
#####
#####
#####
#####"""
]

expected = [
    1,
    1,
    1,
    1,
    2,
    2,
    2,
    2,
    5,
    30
]

@pytest.mark.parametrize("test_input,expected", list(zip(inputs, expected)))
def test_part1_solution(test_input: list[list[str]], expected: int):
    puzzle = Puzzle(raw_input=[list(l) for l in test_input.split("\n")])
    assert puzzle.solution == expected
