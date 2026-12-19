import dice



def main():
    print("Quick and Dirty Diceroller. Enter positive integers only!")

    while True:

        quantity = int(input("Enter how many dice you would like to roll, e.g. 6: "))
        sides = int(input("Enter how many sides the dice have, e.g. 6: "))

        print("Please enter valid whole numbers.")
        rolls = dice.roll_dice(sides, quantity)

        print(f"You rolled {quantity}d{sides}. Your dice rolls are: {rolls}")

        if input("Roll again? (y/n): ").strip().lower() != 'y':
                break

if __name__ == "__main__":
    main()
