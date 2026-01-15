
def get_id_ranges(file_path):
    with open(file=file_path, mode="r", encoding="utf-8") as file:
        line = file.readline()

    id_ranges = line.split(',')

    return id_ranges

def get_repeated_pattern(id, repeat_size):
    """
    Generates the repeated pattern i.e the possible invalid ID.
    """
    part_to_repeat = id[:repeat_size]
    repeat_times = len(id) // repeat_size
    return part_to_repeat * repeat_times

def is_ID_invalid(id: str):
    """
    Checks if ID is invalid.
    """

    half_len_current_ID = len(id) // 2
    current_repeated_size = 1

    while current_repeated_size <= half_len_current_ID:
        number_is_multiple_of_repeated_size = len(id) % current_repeated_size == 0
        if number_is_multiple_of_repeated_size:
            repeated_pattern = get_repeated_pattern(id, current_repeated_size)
            if repeated_pattern == id:
                return True
        current_repeated_size += 1
    
    return False

def get_sum_of_invalid_ids_in_range(start, end):
    """
    Returns a list of invalid IDs in the given range.
    """
    current_ID_checked = start
    half_len_current_ID = len(current_ID_checked) // 2

    # Check if number is multiple of the numbers, i.e repeat sequence, less than half
    # If they are, take the first n times and multiply by the factor and confirm if there's an invalid in the range
    # Then add a number to the first n times part of the number, multiply by factor, confirm if in range.
    # Repeat until we get out of range.
    # Then add a number to the sequence number and repeat the above steps.

    sum_of_invalid_ids = 0
    for id in range(int(start), int(end)+1):
        if is_ID_invalid(str(id)):
            sum_of_invalid_ids += id
    
    return sum_of_invalid_ids


def main():
    file_path = "puzzle.txt"
    total_sum_of_invalids = 0
    for id_range in get_id_ranges(file_path):
        [start, end] = id_range.split('-')
        sum_of_invalids_in_range = get_sum_of_invalid_ids_in_range(start, end)
        total_sum_of_invalids += sum_of_invalids_in_range 
    
    print(total_sum_of_invalids)


main()
