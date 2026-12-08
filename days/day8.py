from importlib.resources import files
from functools import reduce


def part1():

    seed, p_start, p_length = "", 0, 0
    with files("input").joinpath("inputD8.txt").open("r") as textInput:
        # with files("input").joinpath("test.txt").open("r") as textInput:
        lines = textInput.readlines()
        seed = lines[0].strip().lstrip("Seed: ")
        p_start = int(lines[1].strip().lstrip("Password start: "))
        p_length = int(lines[2].strip().lstrip("Password length: "))

    step = 0
    while len(seed) < p_start + p_length:
        to_add = reversed(seed[step : step + step + 1])
        seed += "".join(to_add)
        step += 1
    password = seed[p_start - 1 : p_start - 1 + p_length]

    return password


def part2():

    seed, p_start, p_length = "", 100_000_000_000_000, 0
    # with files("input").joinpath("inputD8.txt").open("r") as textInput:
    with files("input").joinpath("test.txt").open("r") as textInput:
        lines = textInput.readlines()
        seed = lines[0].strip().lstrip("Seed: ")
        p_start += int(lines[1].strip().lstrip("Password start: "))
        p_length = int(lines[2].strip().lstrip("Password length: "))

    step = 0
    while len(seed) < p_start + p_length:
        to_add = reversed(seed[step : step + step + 1])
        seed += "".join(to_add)
        step += 1
    password = seed[p_start - 1 : p_start - 1 + p_length]

    return password
