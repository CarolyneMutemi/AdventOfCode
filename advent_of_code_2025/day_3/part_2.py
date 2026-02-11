# Read the file
def get_battery_banks(file_path: str) -> list:
    with open(file=file_path, mode="r", encoding="utf-8") as file:
        all_banks = file.readlines()
    
    return all_banks

def get_bank_joltage(bank: str) -> int:
    batteries = list(bank.strip())
    batteries_considered = []
    total_batteries = len(batteries)
    batteries_yet_considered = total_batteries
    batteries_needed = 12
    current_battery_index = 0

    while batteries_needed > 0:
        batteries_can_skip = batteries_yet_considered - batteries_needed if batteries_yet_considered > batteries_needed else 0
        end_check_index = current_battery_index + batteries_can_skip + 1
        considered_battery = max(batteries[current_battery_index : end_check_index])
        batteries_considered.append(considered_battery)
        considered_battery_index = current_battery_index + batteries[current_battery_index : end_check_index].index(considered_battery)

        batteries_needed -= 1
        current_battery_index = considered_battery_index + 1
        batteries_yet_considered = total_batteries - current_battery_index

    return ''.join(batteries_considered)

def main():
    all_banks = get_battery_banks("puzzle.txt")
    total_joltage = 0
    for bank in all_banks:
        bank_joltage = get_bank_joltage(bank)
        total_joltage += int(bank_joltage)
    
    print(total_joltage)

main()
