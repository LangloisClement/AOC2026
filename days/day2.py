from importlib.resources import files
from collections import Counter
from functools import reduce

PATERN = "roygbv"


def part1():
    program = ""
    pos, dist = 0, 0
    # with files("input").joinpath("test.txt").open("r") as textInput:
    with files("input").joinpath("inputD2.txt").open("r") as textInput:
        program = textInput.readline()
    for char in program:
        if char in PATERN[pos + 1 :]:
            i = PATERN.index(char)
            dist += i - pos
            pos = i
        else:
            dist += len(PATERN) - pos
            pos = 0
            i = PATERN.index(char)
            dist += i - pos
            pos = i

    return dist
