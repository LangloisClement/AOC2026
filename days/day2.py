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


def part2():
    program = ""
    pos, dist = 0, 0
    # with files("input").joinpath("test.txt").open("r") as textInput:
    with files("input").joinpath("inputD2.txt").open("r") as textInput:
        program = textInput.readline()
    group = Counter(program)
    assembly_prog = {}
    for k, v in group.items():
        assembly_prog[k] = k * v
    new_prog = (
        assembly_prog.get("r", "")
        + assembly_prog.get("v", "")
        + assembly_prog.get("b", "")
        + assembly_prog.get("g", "")
        + assembly_prog.get("y", "")
        + assembly_prog.get("o", "")
    )
    for char in new_prog:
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
