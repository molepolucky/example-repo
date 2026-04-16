def get_age_input():
    user_input = input("Enter your age: ").strip()
    if not user_input.isdigit():
        print("Invalid input. Please enter a valid integer age.")
        return None
    return int(user_input)


def main():
    age = get_age_input()
    if age is None:
        return

    # Oldest allowed age check using a single exit path.
    if age > 100:
        print("Sorry, you're dead.")
        return

    if age >= 65:
        print("Enjoy your retirement!")
    if age >= 40:
        print("You're over the hill.")
    if age < 13:
        print("You qualify for the kiddie discount.")
    if age == 21:
        print("Congrats on your 21st!")

    if not ((age >= 65) or (age >= 40) or (age < 13) or (age == 21)):
        print("Age is but a number.")


if __name__ == "__main__":
    main()
