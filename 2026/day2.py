def parse_input(filename: str) -> list[str]:
    """
    Parse the provided file into waypoints
    """
    waypoints = []
    with open(filename, 'r') as file:
        for line in file:
            waypoints += (list(line.strip()))

    return waypoints


WAYPOINT_POSITIONS = {color: i + 1 for i, color in enumerate(list('roygbv'))}
MAX_POSITION = len(WAYPOINT_POSITIONS)


def part1(waypoints: list[str]) -> float:
    """
    Calculate total distance of traveling as described for the waypoints
    """
    total_distance = 0
    current_position = 1
    for new_waypoint in waypoints:
        new_position = WAYPOINT_POSITIONS[new_waypoint]
        if new_position > current_position:
            total_distance += (new_position - current_position)
        else:
            right_distance = MAX_POSITION - current_position
            total_distance += (right_distance + new_position)
        current_position = new_position

    return total_distance


def part2(waypoints: list[str]) -> float:
    """
    Calculate total distance of traveling as described for rearranged waypoints
    """
    # Count waypoint occurrences
    waypoint_counts = {}
    for new_waypoint in waypoints:
        waypoint_counts[new_waypoint] = waypoint_counts.get(new_waypoint, 0) + 1

    # Calculate total distance
    positions_to_waypoints = {i: color for color, i in WAYPOINT_POSITIONS.items()}
    total_distance = 0
    current_position = 1
    new_waypoint = 'r'
    while waypoint_counts:
        # Calculate total distance of current max distance waypoint
        if new_waypoint in waypoint_counts:
            new_position = WAYPOINT_POSITIONS[new_waypoint]
            new_waypoint_count = waypoint_counts[new_waypoint]

            # Move to new position
            if new_position > current_position:
                initial_distance = new_position - current_position
            else:
                right_distance = MAX_POSITION - current_position
                initial_distance = right_distance + new_position
            current_position = new_position

            # Add remainder of new position loops
            total_distance += (initial_distance + ((new_waypoint_count - 1) * MAX_POSITION))
            waypoint_counts.pop(new_waypoint)

        # Continue iterating to next max distance waypoint
        current_waypoint = new_waypoint
        new_waypoint = positions_to_waypoints[  # Will always be the the next one that exists going backwards
            MAX_POSITION if WAYPOINT_POSITIONS[current_waypoint] == 1 else WAYPOINT_POSITIONS[current_waypoint] - 1]

    return total_distance


if __name__ == '__main__':
    waypoint_list = parse_input('data/day2.txt')

    print(f'part 1: {part1(waypoints=waypoint_list)}')
    print(f'part 2: {part2(waypoints=waypoint_list)}')
