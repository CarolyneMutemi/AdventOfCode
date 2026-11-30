# Read the file

def get_fresh_ranges_and_available_ingredients(file_name):
    with open(file_name, "r") as f:
        separating_line_met = False
        fresh_ranges = []
        available_ingredients = []
        for line in f:
            if line.strip() == "":
                separating_line_met = True
                continue
            if not separating_line_met:
                fresh_ranges.append(line.strip())
            else:
                available_ingredients.append(line.strip())
    
    return fresh_ranges, available_ingredients

def get_range_limits(range):
    low, high = range.split("-")
    return int(low), int(high)

def get_total_fresh_ingredients(fresh_ranges, available_ingredients):
    total_fresh_ingredients = 0
 
    for ingredient in available_ingredients:
        for range in fresh_ranges:
            low, high = get_range_limits(range)
            if int(ingredient) >= low and int(ingredient) <= high:
                total_fresh_ingredients += 1
                break
    
    return total_fresh_ingredients
        

def main():
    fresh_ranges, available_ingredients = get_fresh_ranges_and_available_ingredients("puzzle.txt")
    available_fresh_ingredients = get_total_fresh_ingredients(fresh_ranges, available_ingredients)
    print(available_fresh_ingredients)


if __name__ == "__main__":
    main()
