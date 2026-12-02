from part_1 import get_program, get_distance_map

def get_waypoints_counts(program):
    waypoints_counts = {
        "r": 1, # Because we start at red.
        "v": 0,
        "b": 0,
        "g": 0,
        "y": 0,
        "o": 0
    }

    for waypoint in program:
        waypoints_counts[waypoint] += 1
    
    return waypoints_counts

def get_distance_to_the_next_waypoint(waypoint, waypoints_counts, distance_map):
    pattern = ["r", "v", "b", "g", "y", "o"]
    waypoint_index = pattern.index(waypoint)
    next_best_waypoint_index = waypoint_index + 1

    # Checks if the best next waypoint exists in the program
    # and if it does we get the distance between current waypoint and next
    # if it doesn't we got to the next best waypoint until we are at the end
    # and it'll either return distance between current waypoint and next
    # or 0 if the current waypoint is the last
    while next_best_waypoint_index < len(pattern):
        next_best_waypoint = pattern[next_best_waypoint_index]
        if waypoints_counts[next_best_waypoint] > 0:
            return distance_map[waypoint][next_best_waypoint]
        next_best_waypoint_index += 1
    return 0

def main():
    program = get_program("puzzle.txt")
    waypoints_counts = get_waypoints_counts(program)
    distance_map = get_distance_map()

    furthest_total_distance = 0
    for waypoint, count in waypoints_counts.items():
        if count == 0:
            continue

        distance_between_them = 6 * (count - 1)
        furthest_total_distance += distance_between_them
        distance_to_the_next_waypoint = get_distance_to_the_next_waypoint(waypoint, waypoints_counts, distance_map)
        furthest_total_distance += distance_to_the_next_waypoint
    
    print(furthest_total_distance)


if __name__ == "__main__":
    main()
