from pkg_resources import resource_stream
from collections import Counter
from functools import reduce


def part1():
    inventory: list[int] = []
    # with resource_stream("input", "test.txt") as textInput:
    with resource_stream("input", "inputD1.txt") as textInput:
        inventory = [int(line) for line in textInput.readlines()]

    return reduce(lambda a, c: c[0] * a, Counter(inventory).most_common(3), 1)


def part2():
    inventory: list[int] = []
    # with resource_stream("input", "test.txt") as textInput:
    with resource_stream("input", "inputD1.txt") as textInput:
        inventory = [int(line) for line in textInput.readlines()]

    return reduce(lambda a, c: c[0] * a, Counter(inventory).most_common()[-3:], 1)
