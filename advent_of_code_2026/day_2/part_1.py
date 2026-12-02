def get_program(file_name):
    with open(file_name, "r") as file:
        for line in file:
            program = line.strip()
    return program

def get_distance_map():
    pattern = ["r", "o", "y", "g", "b", "v"]
    pattern_length = len(pattern)

    distance_map = {}

    for waypoint_1_index, waypoint_1 in enumerate(pattern):
        for waypoint_2_index, waypoint_2 in enumerate(pattern):
            if waypoint_1 not in distance_map:
                distance_map[waypoint_1] = {}

            if waypoint_2 == waypoint_1:
                distance_map[waypoint_1][waypoint_2] = pattern_length
            elif waypoint_2_index < waypoint_1_index:
                distance_map[waypoint_1][waypoint_2] = pattern_length - (waypoint_1_index - waypoint_2_index)
            else:
                distance_map[waypoint_1][waypoint_2] = waypoint_2_index - waypoint_1_index
    
    return distance_map

def main():
    program = get_program("test.txt")
    distance_map = get_distance_map()

    total = 0
    current_position = "r"
    for point in program:
        total += distance_map[current_position][point]
        current_position = point
    
    print(total)


if __name__ == "__main__":
    main()