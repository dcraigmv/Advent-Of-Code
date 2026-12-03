from dataclasses import dataclass

@dataclass
class Tree:
    parent: Map
    x: int
    y: int

    def __repr__(self) -> str:
        return f"Tree at x:{self.x}, y:{self.y}"

    def is_self(self, x: int, y: int) -> bool:
        # check if a location is this tree
        return self.x == x and self.y == y

    @property
    def in_squares(self) -> int:
        squares = 0
        # search row
        for y in range(self.y+1, len(self.parent.map)):
            # find a candidate tree for the ne corner
            if self.parent.is_tree(self.x, y):
                # the trees in the other corners should also
                # be this distance away
                distance = y - self.y

                # check the opposite corner and the sw corner
                if self.parent.is_tree(self.x + distance, self.y) \
                    and self.parent.is_tree(self.x + distance, self.y + distance):
                            squares += 1

        return squares

    @property
    def in_rot_squares(self) -> int:
        squares = 0
        # search for next tree clockwise
        for x in range(self.x + 1, len(self.parent.map[0])):
            for y in range(self.y + 1, len(self.parent.map)):
                if self.parent.is_tree(x, y):
                    # we now have a vector to check the se (opposite)
                    # and sw corners
                    d_y = y - self.y
                    d_x = x - self.x

                    # check that the last two trees are there as
                    # predicted
                    opp_tree = self.parent.tree(x - d_y, y + d_x)
                    if opp_tree and self != opp_tree:
                        last_tree = self.parent.tree(opp_tree.x - d_x, opp_tree.y - d_y)

                        if last_tree and self != last_tree:
                            squares += 1

        return squares

@dataclass
class Map:
    map: list[list[str]]

    def is_tree(self, x: int, y: int) -> bool:
        # no wrapping 🎁
        if x < 0 or y < 0:
            return False

        # check the location and return
        # true or false
        try:
            value = self.map[y][x]
            return value == "#"
        except IndexError:
            return False

    def __repr__(self) -> str:
        # spit out the map in a readable
        # format
        map = ""
        for row in self.map:
            for col in row:
                map += col
            map += "\n"

        return map

    def tree(self, x: int, y: int) -> Tree|None:
        # get the tree at this location
        # if it is a tree
        if self.is_tree(x, y):
            return Tree(self, x, y)
