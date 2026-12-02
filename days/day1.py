from importlib.resources import files
from collections import Counter
from functools import reduce


def part1():
    inventory: list[int] = []
    # with files('input').joinpath('test.txt').open('r') as textInput:
    with files("input").joinpath("inputD1.txt").open("r") as textInput:
        inventory = [int(line) for line in textInput.readlines()]

    return reduce(lambda a, c: c[0] * a, Counter(inventory).most_common(3), 1)


def part2():
    inventory: list[int] = []
    # with files('input').joinpath('test.txt').open('r') as textInput:
    with files("input").joinpath("inputD1.txt").open("r") as textInput:
        inventory = [int(line) for line in textInput.readlines()]

    return reduce(lambda a, c: c[0] * a, Counter(inventory).most_common()[-3:], 1)
