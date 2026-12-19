import random


def roll_dice(sides: int, quantity: int) -> list[int]:
    rolls = [random.randint(1, sides) for dice in range(quantity)]
    return rolls
