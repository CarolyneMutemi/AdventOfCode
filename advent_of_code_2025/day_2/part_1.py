# Read the file
file_path = "puzzle.txt"
with open(file=file_path, mode="r", encoding="utf-8") as file:
    line = file.readline()


def find_invalid_in_range(start: str, end: str) -> list:
    """
    Returns a list of invalid IDs in the given range.
    """
    checker_value = start # The current ID number on which we check whether it's an invalid i.e it's a result of a double meaning its length is even.
    start_length_is_even = len(start) % 2 == 0
    if not start_length_is_even:
        checker_value = "1" + ("0" * len(start)) # Getting the next even length number.
        # print("Is not even length, checker_value: ", checker_value)
    
    half_checker_value = checker_value[0: (len(checker_value) // 2)] # Getting the part of the number that should repeat.
    invalid_id = half_checker_value * 2 # Repeated.

    invalid_ids = []

    # print("Is even length: ", start_length_is_even)
    while True:

        # print("Half_checker: ", half_checker_value)

        if int(invalid_id) in range(int(start), int(end)+1):
            invalid_ids.append(int(invalid_id))
            # print("Invalid", invalid_id)
        elif int(invalid_id) > int(end):
            break

        half_checker_value = str(int(half_checker_value) + 1)
        invalid_id = half_checker_value * 2
        

    return invalid_ids


invalid_ids = []
# Get the ranges
id_ranges = line.split(',')
for id_range in id_ranges:
    # Determine the length of the range start and end if even or not.
    # Then, if even, take the half and double it and find if it's within the range.
    # Keep adding 1 to half part and double it and find if it's within the range.
    # If the start isn't even, go to the next upper value e.g if 998 go to 1000 and take the half of it i.e 10
    # And then double the half and find if it's in range.
    [start, end] = id_range.strip().split('-')
    # print(start, end)
    current_invalid_ids = find_invalid_in_range(start, end)
    # print(current_invalid_ids)
    invalid_ids += current_invalid_ids

print(sum(invalid_ids))

# print(find_invalid_in_range("229599", "392092"))