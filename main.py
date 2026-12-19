import randomizer



def main():
    print("Quick and Dirty Diceroller")
    quantity = int(input("Enter how many dice you would like to roll, e.g. 6: "))
    sides = int(input("Enter how many sides the dice have, e.g. 6: "))
    rolls = randomizer.roll_dice(sides, quantity)

    print(f"You rolled {quantity}d{sides}. Your dice rolls are: {rolls}")


if __name__ == "__main__":
    main()
