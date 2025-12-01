from typing import Tuple


# Read the file and get the instructions
file_path = "puzzle.txt"

with open(file=file_path, mode="r", encoding="utf-8") as file:
    instructions = file.readlines()

# Determine the position movements and edge cases.
def go_left(current_reading: int, steps: int, zero_times: int = 0) -> Tuple[int, int]:
    """
    Returns current reading and the number of times zero was visited after minusing the steps
    """
    while steps > current_reading:
        if current_reading > 0:
            zero_times += 1
        steps -= current_reading
        current_reading = 100
    
    return (current_reading - steps), zero_times

def go_right(current_reading: int, steps: int, zero_times: int = 0) -> int:
    """
    Returns current reading and the number of times zero was visited after adding the steps.
    """
    steps_to_upper_limit = 100 - current_reading
    while steps >= steps_to_upper_limit:
        if steps > steps_to_upper_limit:
            zero_times += 1
        current_reading = 0
        steps -= steps_to_upper_limit
        steps_to_upper_limit = 100
    
    return (current_reading + steps), zero_times

# Parse the instructions to get the directions and steps
current_reading = 50
zero_times = 0
for instruction in instructions:
    current_direction = instruction[0]
    current_steps = int(instruction.strip()[1:])

    if current_direction == 'L':
        current_reading, zero_visits = go_left(current_reading, current_steps)
    elif current_direction == 'R':
        current_reading, zero_visits = go_right(current_reading, current_steps)
    else:
        print("Unexpected direction: ", current_direction)
        break

    zero_times += zero_visits
    if current_reading == 0:
        zero_times += 1

print("Password is: ", zero_times)