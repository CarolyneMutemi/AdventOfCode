# Read the file
def get_battery_banks(file_path: str) -> list:
    with open(file=file_path, mode="r", encoding="utf-8") as file:
        all_banks = file.readlines()
    
    return all_banks

def get_bank_joltage(bank_batteries: str) -> int:
    batteries = list(bank_batteries.strip())
    number_of_batteries = len(batteries)
    first_digit = None
    second_digit = None

    highest_joltage = max(batteries)
    last_index = number_of_batteries - 1
    highest_joltage_index = batteries.index(highest_joltage)

    if highest_joltage_index != last_index:
        first_digit = highest_joltage
        second_digit = max(batteries[highest_joltage_index+1:])
    else:
        second_digit = highest_joltage
        batteries.remove(highest_joltage)
        second_highest_joltage = max(batteries)
        first_digit = second_highest_joltage

    return int(first_digit + second_digit)


# Get largest number and their first index.
# If not at the end use it as the 1st digit and locate the largest number in the remaining numbers from the current largest number's index.
# If largest number at the end, use it as the second digit and locate the second largest number and use it as the 1st.


def main():
    all_banks = get_battery_banks("./puzzle.txt")
    total_joltage = 0
    for bank in all_banks:
        total_joltage += get_bank_joltage(bank)
    
    print(total_joltage)


main()
