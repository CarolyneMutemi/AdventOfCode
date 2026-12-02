def get_containers_ids(file_name):
    containers_ids = []

    with open(file_name, "r") as file:
        for line in file:
            containers_ids.append(int(line.strip()))
    
    return containers_ids

def increment_id_count(ids_count, container_id):
    if container_id in ids_count:
        ids_count[container_id] += 1
    else:
        ids_count[container_id] = 1

def initialize_first_three(most_common, container_id):
    less_than_three_being_tracked = len(most_common) < 3
    container_id_not_tracked = container_id not in most_common

    if less_than_three_being_tracked and container_id_not_tracked:
        most_common.append(container_id)
    
    return len(most_common) == 3

def check_if_most_common(ids_count, most_common, container_id):
    id_count = ids_count[container_id]

    third_position = most_common[2]
    second_position = most_common[1]
    first_position = most_common[0]
    
    is_first = container_id == first_position
    is_second = container_id == second_position
    is_third = container_id == third_position

    greater_than_first = id_count > ids_count[first_position]
    greater_than_second = id_count > ids_count[second_position]
    greater_than_third = id_count > ids_count[third_position]

    if is_first:
        return
    if is_second:
        if greater_than_first:
            most_common[1] = most_common[0]
            most_common[0] = container_id
        return
    if is_third:
        if greater_than_first:
            most_common[2] = most_common[1]
            most_common[1] = most_common[0]
            most_common[0] = container_id
        elif greater_than_second:
            most_common[2] = most_common[1]
            most_common[1] = container_id
        return
    else:
        if greater_than_first:
            most_common[2] = most_common[1]
            most_common[1] = most_common[0]
            most_common[0] = container_id
        elif greater_than_second:
            most_common[2] = most_common[1]
            most_common[1] = container_id
        elif greater_than_third:
            most_common[2] = container_id
        return

def get_the_three_most_common_ids(containers_ids):
    most_common = []
    ids_count = {}

    for container_id in containers_ids:
        increment_id_count(ids_count, container_id)
        most_common_initialized = initialize_first_three(most_common, container_id)

        if most_common_initialized:
            check_if_most_common(ids_count, most_common, container_id)

    return most_common

def main():
    containers_ids = get_containers_ids("puzzle.txt")

    three_most_common_ids = get_the_three_most_common_ids(containers_ids)

    product = 1
    for common_id in three_most_common_ids:
        product *= common_id
    
    print(product)


if __name__ == "__main__":
    main()
