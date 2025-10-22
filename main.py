MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1


def deposit():
    while True:
        amount = input("What would you like to deposit? $")
        if amount.isdigit():  # check if it's a valid number
            amount = int(amount)  # convert to an int
            if amount > 0:
                break
            else:
                print("Amount must be greater then 0.")
        else:
            print("Please enter a number.")

    return amount


def get_number_of_lines():
    while True:
        lines = input(
            "Enter the number of lines to bet on (1-" + str(MAX_LINES) + ")?")
        if lines.isdigit():  # check if it's a valid number
            lines = int(lines)  # convert to an int
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print("Enter a valid number of lines.")
        else:
            print("Please enter a number.")

    return lines


def get_bet():
    while True:
        amount = input("What would you like to bet on each line? $")
        if amount.isdigit():  # check if it's a valid number
            amount = int(amount)  # convert to an int
            if MIN_BET <= amount < MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} to ${MAX_BET}")
        else:
            print("Please enter a number.")

    return amount


def main():
    balance = deposit()
    lines = get_number_of_lines()
    bet = get_bet()
    total_bet = bet * lines
    print(
        f"you are betting ${bet} on lines {lines}. Total bet s equal to ${total_bet}")


main()
