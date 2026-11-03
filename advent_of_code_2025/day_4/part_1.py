from typing import Optional, Literal

def parse_input(file_path):
    grid = []
    with open(file_path, "r") as f:
        for line in f:
            grid.append(list(line.strip()))
    
    return grid

def get_neighbours(row: Optional[str], current_roll_index: int, level: Literal["top", "same", "below"]) -> int:
    if not row:
        return 0

    width = len(row)
    not_at_left_edge = current_roll_index > 0
    not_at_right_edge = current_roll_index < (width - 1)
    is_top_or_below = level == "top" or level == "below"

    left = 1 if not_at_left_edge and row[current_roll_index - 1] == '@' else 0
    right = 1 if not_at_right_edge and row[current_roll_index + 1] == '@' else 0
    above_or_below = 1 if is_top_or_below and row[current_roll_index] == '@' else 0

    return left + right + above_or_below       

def main():
    grid = parse_input("puzzle.txt")
    accessible_rolls = 0
    for row_index, row in enumerate(grid):
        stripped_row = row.strip()
        is_top_row = row_index == 0
        is_bottom_row = row_index == len(grid) - 1
        for element_index, element in enumerate(stripped_row):
            is_roll = element == '@'
            top_row = None if is_top_row else grid[row_index - 1].strip()
            bottom_row = None if is_bottom_row else grid[row_index + 1].strip()

            if is_roll:
                top_neighbours = get_neighbours(top_row, element_index, 'top')
                side_neighbours = get_neighbours(row, element_index, 'same')
                bottom_neighbours = get_neighbours(bottom_row, element_index, 'below')

                total_neighbours = top_neighbours + side_neighbours + bottom_neighbours
                accessible_rolls += 1 if total_neighbours < 4 else 0
    
    print(accessible_rolls)

if __name__ == "__main__":
    main()
