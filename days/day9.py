from importlib.resources import files
from functools import reduce


def check_posible_neighour(mainborad: list[str], l: int, c: int):
    r, up, down, left, right = 0, None, None, None, None
    # UP
    if l > 0:
        if up := mainborad[l - 1][c] in ".|F7":
            r += 1
    # DOWN
    if l < len(mainborad) - 1:
        if down := mainborad[l + 1][c] in ".|LJ":
            r += 1
    # LEFT
    if c > 0:
        if left := mainborad[l][c - 1] in ".-LF":
            r += 1
    # RIGHT
    if c < len(mainborad[0]) - 1:
        if right := mainborad[l][c + 1] in ".-7J":
            r += 1

    # Continuity of circuit rule
    if up and down and (mainborad[l - 1][c] != "." and mainborad[l + 1][c] != "."):
        mainborad[l] = mainborad[l][:c] + "|" + mainborad[l][c + 1 :]
        return (l, c, "|")
    if left and right and (mainborad[l][c - 1] != "." and mainborad[l][c + 1] != "."):
        mainborad[l] = mainborad[l][:c] + "-" + mainborad[l][c + 1 :]
        return (l, c, "-")
    if up and left and (mainborad[l - 1][c] != "." and mainborad[l][c - 1] != "."):
        mainborad[l] = mainborad[l][:c] + "J" + mainborad[l][c + 1 :]
        return (l, c, "J")
    if up and right and (mainborad[l - 1][c] != "." and mainborad[l][c + 1] != "."):
        mainborad[l] = mainborad[l][:c] + "L" + mainborad[l][c + 1 :]
        return (l, c, "L")
    if down and left and (mainborad[l + 1][c] != "." and mainborad[l][c - 1] != "."):
        mainborad[l] = mainborad[l][:c] + "7" + mainborad[l][c + 1 :]
        return (l, c, "7")
    if down and right and (mainborad[l + 1][c] != "." and mainborad[l][c + 1] != "."):
        mainborad[l] = mainborad[l][:c] + "F" + mainborad[l][c + 1 :]
        return (l, c, "F")
    if r == 2:
        if up and down:
            mainborad[l] = mainborad[l][:c] + "|" + mainborad[l][c + 1 :]
            return (l, c, "|")
        if up and left:
            mainborad[l] = mainborad[l][:c] + "J" + mainborad[l][c + 1 :]
            return (l, c, "J")
        if up and right:
            mainborad[l] = mainborad[l][:c] + "L" + mainborad[l][c + 1 :]
            return (l, c, "L")
        if down and left:
            mainborad[l] = mainborad[l][:c] + "7" + mainborad[l][c + 1 :]
            return (l, c, "7")
        if down and right:
            mainborad[l] = mainborad[l][:c] + "F" + mainborad[l][c + 1 :]
            return (l, c, "F")
        if left and right:
            mainborad[l] = mainborad[l][:c] + "-" + mainborad[l][c + 1 :]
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

    changes = []
    L = len(mainboard)
    C = len(mainboard[0])
    while True:
        changed = False
        for l in range(L):
            for c in range(C):
                if mainboard[l][c] != ".":
                    continue
                posible_neighour = check_posible_neighour(mainboard, l, c)
                if len(posible_neighour) == 3:
                    changed = True
                    changes.append(posible_neighour)
        if not changed:
            break

    return calc_print_time(mainboard)
