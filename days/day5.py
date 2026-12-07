from importlib.resources import files
from functools import reduce
from itertools import combinations, permutations, product
import re

r_number = r"\[(\d)\]"
r_multi = r"\[\*(\d)\]"
r_div = r"\[/(\d)\]"
r_change = r"\[(\d)->(\d)\]"
r_oct = r"\[oct\]"
r_bksp = r"\[bksp\]"


def calc_button(input):
    r = 0
    for i in input:
        m = re.match(r_bksp, i)
        if m:
            r //= 10
            continue
        m = re.match(r_oct, i)
        if m:
            temp = int(oct(r)[2:])
            r = temp if len(str(temp)) < 5 else r
            continue
        m = re.match(r_number, i)
        if m:
            temp = 10 * r + int(m.group(1))
            r = temp if len(str(temp)) < 5 else r
            continue
        m = re.match(r_multi, i)
        if m:
            temp = r * int(m.group(1))
            r = temp if len(str(temp)) < 5 else r
            continue
        m = re.match(r_div, i)
        if m:
            r //= int(m.group(1))
            continue
        m = re.match(r_change, i)
        if m:
            t = str(r)
            t = t.replace(m.group(1), m.group(2))
            r = int(t)
            continue

    return r


def part1():

    buttons = []
    with files("input").joinpath("inputD5.txt").open("r") as textInput:
        # with files("input").joinpath("test.txt").open("r") as textInput:
        buttons = textInput.readline().strip().split(" ")

    combos_1 = list(product(buttons, repeat=1))
    combos_2 = list(product(buttons, repeat=2))
    combos_3 = list(product(buttons, repeat=3))
    res = set([0])
    for c1 in combos_1:
        res.add(calc_button(c1))

    for c2 in combos_2:
        res.add(calc_button(c2))

    for c3 in combos_3:
        res.add(calc_button(c3))

    return reduce(lambda a, r: a + r, res, 0)


def part2():

    buttons = []
    # with files("input").joinpath("inputD5.txt").open("r") as textInput:
    with files("input").joinpath("test.txt").open("r") as textInput:
        buttons = textInput.readline().strip().split(" ")

    combos = [list(product(buttons, repeat=n)) for n in range(len(buttons)+1)]
    res = set([0])
    for cs in combos:
        for cb in cs:
            res.add(calc_button(cb))

    return reduce(lambda a, r: a + r, res, 0)
