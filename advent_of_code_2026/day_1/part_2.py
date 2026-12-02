from part_1 import get_containers_ids, increment_id_count

def main():
    containers_ids = get_containers_ids("puzzle.txt")
    ids_count = {}
    least_common_ids = []

    for container_id in containers_ids:
        increment_id_count(ids_count, container_id)
    
    for container_id, count in ids_count.items():
        if len(least_common_ids) < 3:
            least_common_ids.append(container_id)
            least_common_ids.sort(key=lambda container_id: ids_count[container_id])
        else:
            if count < ids_count[least_common_ids[0]]:
                least_common_ids[2] = least_common_ids[1]
                least_common_ids[1] = least_common_ids[0]
                least_common_ids[0] = container_id
            elif count < ids_count[least_common_ids[1]]:
                least_common_ids[2] = least_common_ids[1]
                least_common_ids[1] = container_id
            elif count < ids_count[least_common_ids[2]]:
                least_common_ids[2] = container_id

    product = 1
    for container_id in least_common_ids:
        product *= container_id
    
    print(product)


if __name__ == "__main__":
    main()
