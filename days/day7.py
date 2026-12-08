from importlib.resources import files
from functools import reduce
import re

r_exact = r"(?P<id>\w+) is at (?P<x_coord>\d+),(?P<y_coord>\d+)"
r_rela = r"(?P<id>\w+) is (?P<rel_x>[+-]\d+),(?P<rel_y>[+-]\d+) from (?P<rel_id>\w+)"
r_between = r"(?P<id>\w+) is between (?P<bet_id1>\w+) and (?P<bet_id2>\w+)"


def resolv_rel(id, points):
    rel_x = points[id][1]
    rel_y = points[id][2]
    rel_id = points[id][3]
    if rel_id not in points:
        raise IndexError(f"{rel_id} is not in points!")
    if len(points[rel_id]) == 2:
        points[id] = [
            points[rel_id][0] + rel_x,
            points[rel_id][1] + rel_y,
        ]
    elif points[rel_id][0] == "rel":
        resolv_rel(rel_id, points)
        points[id] = [
            points[rel_id][0] + rel_x,
            points[rel_id][1] + rel_y,
        ]
    elif points[rel_id][0] == "bet":
        resolv_bet(rel_id, points)
        points[id] = [
            points[rel_id][0] + rel_x,
            points[rel_id][1] + rel_y,
        ]


def resolv_bet(id, points):
    bet_id1 = points[id][1]
    bet_id2 = points[id][2]
    if bet_id1 not in points or bet_id2 not in points:
        raise IndexError(f"Missing {bet_id1} or {bet_id2} in points!")
    if len(points[bet_id1]) == 2:
        pass
    elif points[bet_id1][0] == "rel":
        resolv_rel(bet_id1, points)
    elif points[bet_id1][0] == "bet":
        resolv_bet(bet_id1, points)
    if len(points[bet_id2]) == 2:
        pass
    elif points[bet_id2][0] == "rel":
        resolv_rel(bet_id2, points)
    elif points[bet_id2][0] == "bet":
        resolv_bet(bet_id2, points)
    points[id] = [
        (points[bet_id1][0] + points[bet_id2][0]) // 2,
        (points[bet_id1][1] + points[bet_id2][1]) // 2,
    ]


def part1():

    points = dict()
    with files("input").joinpath("inputD7.txt").open("r") as textInput:
        # with files("input").joinpath("test.txt").open("r") as textInput:
        for line in textInput.readlines():
            line = line.strip()
            m = re.match(r_exact, line)
            if m:
                vals = m.groupdict()
                points[vals["id"]] = [int(vals["x_coord"]), int(vals["y_coord"])]
                continue
            m = re.match(r_rela, line)
            if m:
                vals = m.groupdict()
                points[vals["id"]] = (
                    [
                        points[vals["rel_id"]][0] + int(vals["rel_x"]),
                        points[vals["rel_id"]][1] + int(vals["rel_y"]),
                    ]
                    if vals["rel_id"] in points and len(points[vals["rel_id"]]) == 2
                    else ["rel", int(vals["rel_x"]), int(vals["rel_y"]), vals["rel_id"]]
                )
                continue

            m = re.match(r_between, line)
            if m:
                vals = m.groupdict()
                points[vals["id"]] = (
                    [
                        (points[vals["bet_id1"]][0] + points[vals["bet_id2"]][0]) // 2,
                        (points[vals["bet_id1"]][1] + points[vals["bet_id2"]][1]) // 2,
                    ]
                    if (vals["bet_id1"] in points and len(points[vals["bet_id1"]]) == 2)
                    and (
                        vals["bet_id2"] in points and len(points[vals["bet_id2"]]) == 2
                    )
                    else ["bet", vals["bet_id1"], vals["bet_id2"]]
                )

    if points["SHOVEL"][0] == "rel":
        resolv_rel("SHOVEL", points)
    else:
        resolv_bet("SHOVEL", points)

    return f"{points['SHOVEL']}"
