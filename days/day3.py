from importlib.resources import files
from collections import Counter
from functools import reduce


def part1():

    grid = []
    with files("input").joinpath("inputD3.txt").open("r") as textInput:
        # with files("input").joinpath("test.txt").open("r") as textInput:
        grid = [line.strip() for line in textInput.readlines()]
    nb_square = 0
    L = len(grid)
    C = len(grid[0])
    for l in range(L):
        for c in range(C):
            if grid[l][c] == ".":
                continue
            for cc in range(c + 1, C):
                if grid[l][cc] == "#":
                    dist = cc - c
                    if l + dist >= L:
                        continue
                    nb_square += (
                        1
                        if grid[l + dist][c] == "#" and grid[l + dist][cc] == "#"
                        else 0
                    )

    return nb_square


def part2():

    grid = []
    with files("input").joinpath("inputD3.txt").open("r") as textInput:
        # with files("input").joinpath("test.txt").open("r") as textInput:
        grid = [line.strip() for line in textInput.readlines()]
    nb_square = 0
    L = len(grid)
    C = len(grid[0])
    for l in range(L):
        for c in range(C):
            if grid[l][c] == ".":
                continue
            for ll in range(l, L):
                dist_l = ll - l
                for cc in range(c + 1, C):
                    dist_c = cc - c
                    if grid[ll][cc] == "#":
                        if (
                            l + dist_c >= L
                            or c - dist_l < 0
                            or l + dist_l + dist_c >= L
                            or c + dist_c - dist_l < 0
                        ):
                            continue
                        nb_square += (
                            1
                            if grid[l + dist_c][c - dist_l] == "#"
                            and grid[l + dist_l + dist_c][c + dist_c - dist_l] == "#"
                            else 0
                        )

    return nb_square
