import pytest
from part2 import Puzzle

inputs = [
    """#...#
.....
.....
.....
#...#""",
    """.#...
....#
.....
#....
...#.""",
    """..#..
.....
#...#
.....
..#..""",
    """....#..
.......
#......
.......
......#
.......
..#....""",


    """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
    """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",


    """#.###
.##.#
##.##
.#.#.
.##.#""",


    """#######
#######
#######
#######
#######
#######
#######"""
]

expected = [
    1,
    1,
    1,
    1,

    6,
    6,

    5,

    196
]

@pytest.mark.parametrize("test_input,expected", list(zip(inputs, expected)))
def test_part2_solution(test_input: list[list[str]], expected: int):
    puzzle = Puzzle(raw_input=[list(l) for l in test_input.split("\n")])
    assert puzzle.solution == expected
