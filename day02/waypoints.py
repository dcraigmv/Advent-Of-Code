class Waypoints:
    current_waypoint_index: int = 0

    @property
    def waypoints(self) -> list[str]:
        return list("roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv")

    def waypoint(self, index: int) -> str:
        # fetch a waypoint looping off
        # the end of the array back to the start
        return self.waypoints[index % len(self.waypoints)]

    @property
    def current_waypoint(self) -> str:
        return self.waypoint(self.current_waypoint_index)

    def swap_waypoint(self, input: str, first: int, second: int) -> str:
        list_input = list(input)
        list_input[first], list_input[second] = list_input[second], list_input[first]
        return "".join(list_input)

    def move_by(self, distance: int) -> int:
        self.current_waypoint_index += distance
        return self.current_waypoint_index

    def get_distance(self, instruction: str) -> int:
        index = self.current_waypoint_index
        distance = 0

        # special case we are already on a
        # waypoint with the same color, skip on
        if self.waypoint(index) == instruction:
            distance += 1
            index += 1

        while True:
            current_waypoint = self.waypoint(index)
            if current_waypoint != instruction:
                distance += 1
                index += 1
            else:
                break

        return distance