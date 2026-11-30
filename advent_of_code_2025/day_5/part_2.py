from part_1 import get_fresh_ranges_and_available_ingredients

def convert_range_to_integer_list(range_string):
    range_limits = range_string.split("-")
    range_limits[0] = int(range_limits[0])
    range_limits[1] = int(range_limits[1])

    return range_limits

def check_input_range_is_engulfed_by_unique_range(input_range, unique_range):
    input_range_lower_limit = input_range[0]
    input_range_upper_limit = input_range[1]

    unique_range_lower_limit = unique_range[0]
    unique_range_upper_limit = unique_range[1]

    input_lower_limit_is_within_unique_range = (input_range_lower_limit >=  unique_range_lower_limit) and (input_range_lower_limit <= unique_range_upper_limit)
    input_upper_limit_is_within_unique_range = (input_range_upper_limit >=  unique_range_lower_limit) and (input_range_upper_limit <= unique_range_upper_limit)

    if input_lower_limit_is_within_unique_range and input_upper_limit_is_within_unique_range:
        return True
    return False

def check_input_extends_unique_range_to_the_left(input_range, unique_range):
    input_range_lower_limit = input_range[0]
    input_range_upper_limit = input_range[1]

    unique_range_lower_limit = unique_range[0]
    unique_range_upper_limit = unique_range[1]

    input_lower_is_below_unique_lower = input_range_lower_limit < unique_range_lower_limit
    input_upper_is_above_unique_lower = input_range_upper_limit >= unique_range_lower_limit

    if input_lower_is_below_unique_lower and input_upper_is_above_unique_lower:
        return True
    return False

def check_input_extends_unique_range_to_the_right(input_range, unique_range):
    input_range_lower_limit = input_range[0]
    input_range_upper_limit = input_range[1]

    unique_range_lower_limit = unique_range[0]
    unique_range_upper_limit = unique_range[1]

    input_lower_is_below_unique_upper = input_range_lower_limit <= unique_range_upper_limit
    input_upper_is_above_unique_upper = input_range_upper_limit > unique_range_upper_limit

    if input_lower_is_below_unique_upper and input_upper_is_above_unique_upper:
        return True
    return False

def check_if_extension_modifies_next_ranges(unique_ranges, unique_range_index):
    unique_range = unique_ranges[unique_range_index]

    while True:
        next_index = unique_range_index + 1
        if next_index < len(unique_ranges):
            next_range = unique_ranges[next_index]
        else:
            break
        next_range_is_engulfed_by_current_range = check_input_range_is_engulfed_by_unique_range(next_range, unique_range)
        if next_range_is_engulfed_by_current_range:
            del unique_ranges[next_index]
        else:
            next_range_extends_current_range_to_the_right = check_input_extends_unique_range_to_the_right(next_range, unique_range)
            if next_range_extends_current_range_to_the_right:
                unique_ranges[unique_range_index][1] = next_range[1]
                del unique_ranges[next_index]
            break
    
    return unique_ranges[unique_range_index]

def get_total_number_of_fresh_ids(unique_ranges_list):
    number_of_fresh_ids = 0

    for unique_range in unique_ranges_list:
        upper_limit = unique_range[1]
        lower_limit = unique_range[0]
        difference = (upper_limit + 1) - lower_limit

        number_of_fresh_ids += difference
    
    return number_of_fresh_ids


def main():
    input_ranges, _ = get_fresh_ranges_and_available_ingredients("puzzle.txt")
    unique_ranges = []

    for input_range in input_ranges:
        input_range = convert_range_to_integer_list(input_range)
        should_skip_insertion = False

        for unique_range_index, unique_range in enumerate(unique_ranges):
            input_range_is_engulfed = check_input_range_is_engulfed_by_unique_range(input_range, unique_range)
            if input_range_is_engulfed:
                should_skip_insertion = True
                break

            input_extends_unique_range_to_the_left = check_input_extends_unique_range_to_the_left(input_range, unique_range)
            if input_extends_unique_range_to_the_left:
                should_skip_insertion = True
                unique_range[0] = input_range[0]

            input_extends_unique_range_to_the_right = check_input_extends_unique_range_to_the_right(input_range, unique_range)
            if input_extends_unique_range_to_the_right:
                should_skip_insertion = True
                unique_range[1] = input_range[1]
                unique_range = check_if_extension_modifies_next_ranges(unique_ranges, unique_range_index)
            
            unique_ranges[unique_range_index] = unique_range
            
            if not should_skip_insertion:
                input_range_upper_limit = input_range[1]
                unique_range_lower_limit = unique_range[0]
                should_insert_at_current_index = input_range_upper_limit < unique_range_lower_limit

                if should_insert_at_current_index:
                    unique_ranges.insert(unique_range_index, input_range)
                    should_skip_insertion = True
                    break
        
        if not should_skip_insertion:
            unique_ranges.append(input_range)

    number_of_fresh_ids = get_total_number_of_fresh_ids(unique_ranges)
    print(number_of_fresh_ids)

if __name__ == "__main__":
    main()
