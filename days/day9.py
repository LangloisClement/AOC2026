from importlib.resources import files
from functools import reduce


def fix_pos(mainboard: list[str], l: int, c: int):
    r, up, down, left, right = 0, None, None, None, None
    # UP
    if l > 0:
        if up := mainboard[l - 1][c] in ".|F7":
            r += 1
    # DOWN
    if l < len(mainboard) - 1:
        if down := mainboard[l + 1][c] in ".|LJ":
            r += 1
    # LEFT
    if c > 0:
        if left := mainboard[l][c - 1] in ".-LF":
            r += 1
    # RIGHT
    if c < len(mainboard[0]) - 1:
        if right := mainboard[l][c + 1] in ".-7J":
            r += 1

    # Continuity of circuit rule
    if up and down and (mainboard[l - 1][c] != "." and mainboard[l + 1][c] != "."):
        mainboard[l] = mainboard[l][:c] + "|" + mainboard[l][c + 1 :]
        return (l, c, "|")
    if left and right and (mainboard[l][c - 1] != "." and mainboard[l][c + 1] != "."):
        mainboard[l] = mainboard[l][:c] + "-" + mainboard[l][c + 1 :]
        return (l, c, "-")
    if up and left and (mainboard[l - 1][c] != "." and mainboard[l][c - 1] != "."):
        mainboard[l] = mainboard[l][:c] + "J" + mainboard[l][c + 1 :]
        return (l, c, "J")
    if up and right and (mainboard[l - 1][c] != "." and mainboard[l][c + 1] != "."):
        mainboard[l] = mainboard[l][:c] + "L" + mainboard[l][c + 1 :]
        return (l, c, "L")
    if down and left and (mainboard[l + 1][c] != "." and mainboard[l][c - 1] != "."):
        mainboard[l] = mainboard[l][:c] + "7" + mainboard[l][c + 1 :]
        return (l, c, "7")
    if down and right and (mainboard[l + 1][c] != "." and mainboard[l][c + 1] != "."):
        mainboard[l] = mainboard[l][:c] + "F" + mainboard[l][c + 1 :]
        return (l, c, "F")
    if r == 2:
        if up and down:
            mainboard[l] = mainboard[l][:c] + "|" + mainboard[l][c + 1 :]
            return (l, c, "|")
        if up and left:
            mainboard[l] = mainboard[l][:c] + "J" + mainboard[l][c + 1 :]
            return (l, c, "J")
        if up and right:
            mainboard[l] = mainboard[l][:c] + "L" + mainboard[l][c + 1 :]
            return (l, c, "L")
        if down and left:
            mainboard[l] = mainboard[l][:c] + "7" + mainboard[l][c + 1 :]
            return (l, c, "7")
        if down and right:
            mainboard[l] = mainboard[l][:c] + "F" + mainboard[l][c + 1 :]
            return (l, c, "F")
        if left and right:
            mainboard[l] = mainboard[l][:c] + "-" + mainboard[l][c + 1 :]
            return (l, c, "-")
    return ()


def calc_print_time(mainboard: list[str]):

    r = 0
    for l in range(len(mainboard)):
        for c in range(len(mainboard[0])):
            match mainboard[l][c]:
                case "|":
                    r += (1 + l * 1 + c * 1000) * 2
                case "-":
                    r += (1 + l * 1 + c * 1000) * 3
                case "F":
                    r += (1 + l * 1 + c * 1000) * 5
                case "7":
                    r += (1 + l * 1 + c * 1000) * 7
                case "L":
                    r += (1 + l * 1 + c * 1000) * 11
                case "J":
                    r += (1 + l * 1 + c * 1000) * 13
                case _:
                    pass
    return r


def part1():

    mainboard = []
    with files("input").joinpath("inputD9.txt").open("r") as textInput:
        # with files("input").joinpath("test.txt").open("r") as textInput:
        mainboard = [line.strip() for line in textInput.readlines()]

    L = len(mainboard)
    C = len(mainboard[0])
    while True:
        changed = False
        for l in range(L):
            for c in range(C):
                if mainboard[l][c] != ".":
                    continue
                if fix_pos(mainboard, l, c):
                    changed = True
        if not changed:
            break

    return calc_print_time(mainboard)
