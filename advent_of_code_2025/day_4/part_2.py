#!/usr/bin/python3

from part_1 import parse_input
import copy

# 1. Loop through everything and mark the removable
# 2. Go to the marked and remove them then check their neighbours for change of state to removable
# 3. Repeat step two until the removable list is empty.

def get_first_round_of_removables(grid):
    removables = []
    number_of_rolls_at_start = 0
    for row_number, row in enumerate(grid):
        for roll_number, roll in enumerate(row):
            if roll == "@":
                number_of_rolls_at_start += 1
            if is_removable(grid, row_number, roll_number):
                removables.append((row_number, roll_number))
    
    return number_of_rolls_at_start, removables

def is_removable(grid, row_number, roll_number):
    if not is_roll(grid, row_number, roll_number):
        return False

    neigbours_threshold = 4
    total_neighbours = get_number_of_neighbours(grid, row_number, roll_number)

    return total_neighbours < neigbours_threshold

def is_roll(grid, row_number, roll_number):
    grid_height = len(grid)
    row_length = len(grid[0])

    if row_number >= grid_height or row_number < 0:
        return False
    
    if roll_number >= row_length or roll_number < 0:
        return False
    
    return grid[row_number][roll_number] == "@"

def get_number_of_neighbours(grid, row_number, roll_number):
    if not is_roll(grid, row_number, roll_number):
        return 0
    
    top_neighbour = 1 if is_roll(grid, (row_number - 1), (roll_number)) else 0
    top_left_neighbour = 1 if is_roll(grid, (row_number - 1), (roll_number - 1)) else 0
    top_right_neighbour = 1 if is_roll(grid, (row_number - 1), (roll_number + 1)) else 0
    left_neighbour = 1 if is_roll(grid, (row_number), (roll_number - 1)) else 0
    right_neighbour = 1 if is_roll(grid, (row_number), (roll_number + 1)) else 0
    bottom_neighbour = 1 if is_roll(grid, (row_number + 1), (roll_number)) else 0
    bottom_left_neighbour = 1 if is_roll(grid, (row_number + 1), (roll_number - 1)) else 0
    bottom_right_neighbour = 1 if is_roll(grid, (row_number + 1), (roll_number + 1)) else 0

    total_neighbours = top_neighbour + top_left_neighbour + top_right_neighbour + left_neighbour + right_neighbour + bottom_neighbour + bottom_left_neighbour + bottom_right_neighbour

    return total_neighbours

def remove_removables(grid, removables):
    for roll in removables:
        row_number, roll_number = roll
        roll_neighbours = get_neighbours_of_roll(grid, row_number, roll_number)
        removables.remove(roll)
        grid[row_number][roll_number] = "."
        removables = check_neighbours_for_removal(grid, removables, roll_neighbours)
    return (grid, removables)

def get_neighbours_of_roll(grid, row_number, roll_number):
    neighbours = []

    top_neighbour = is_roll(grid, (row_number - 1), (roll_number))
    if top_neighbour:
        neighbours.append(((row_number - 1), (roll_number)))
    
    top_left_neighbour = is_roll(grid, (row_number - 1), (roll_number - 1))
    if top_left_neighbour:
        neighbours.append(((row_number - 1),(roll_number - 1)))
    
    top_right_neighbour = is_roll(grid, (row_number - 1), (roll_number + 1))
    if top_right_neighbour:
        neighbours.append(((row_number - 1), (roll_number + 1)))
    
    left_neighbour = is_roll(grid, (row_number), (roll_number - 1))
    if left_neighbour:
        neighbours.append(((row_number), (roll_number - 1)))

    right_neighbour = is_roll(grid, (row_number), (roll_number + 1))
    if right_neighbour:
        neighbours.append(((row_number), (roll_number + 1)))

    bottom_neighbour = is_roll(grid, (row_number + 1), (roll_number))
    if bottom_neighbour:
        neighbours.append(((row_number + 1), (roll_number)))
    
    bottom_left_neighbour = is_roll(grid, (row_number + 1), (roll_number - 1))
    if bottom_left_neighbour:
        neighbours.append(((row_number + 1), (roll_number - 1)))
    
    bottom_right_neighbour = is_roll(grid, (row_number + 1), (roll_number + 1))
    if bottom_right_neighbour:
        neighbours.append(((row_number + 1), (roll_number + 1)))
    
    return neighbours



def check_neighbours_for_removal(grid, removables, roll_neighbours):
    for roll in roll_neighbours:
        row_number, roll_number = roll
        number_of_neighbours = get_number_of_neighbours(grid, row_number, roll_number)

        if number_of_neighbours < 4:
            removables.append(roll)
    
    return removables

def remove_rolls(grid, removables):

    while len(removables) > 0:
        grid, removables = remove_removables(grid, removables)
    
    return grid


def main():
    grid = parse_input("puzzle.txt")

    number_of_rolls_at_start, removables = get_first_round_of_removables(grid)

    final_grid = remove_rolls(grid, removables)

    unremovable_rolls = 0

    for row in final_grid:
        for roll in row:
            if roll == "@":
                unremovable_rolls += 1

    print(number_of_rolls_at_start - unremovable_rolls)


if __name__ == "__main__":
    main()