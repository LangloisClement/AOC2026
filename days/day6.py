from importlib.resources import files
from functools import reduce


def part1():

    net: dict[int, set[int]] = {}
    # with files("input").joinpath("inputD6.txt").open("r") as textInput:
    with files("input").joinpath("test.txt").open("r") as textInput:
        for line in textInput.readlines():
            line = line.strip()
            key, connections = line.split("-")
            key = int(key)
            connections = [int(c) for c in connections.split(",")]
            a = net.get(key, set()).union(connections)
            net[key] = a
            for c in connections:
                a = net.get(c, set()).union([key])
                net[c] = a
            
    corner,border=[],[]
    

    return -1
