"""Advent of Code 2026 Day 1 Solution."""

from collections import Counter
from heapq import nlargest, nsmallest
from math import prod

from get_input import get_input, line_parser


def part1(ids, pick=nlargest):
    # Product of the three ids with the highest (or lowest) counts
    counts = Counter(ids)
    return prod(pick(3, counts, key=counts.__getitem__))


def part2(ids):
    return part1(ids, pick=nsmallest)


TEST_INPUT = '''
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
'''


def test_part1():
    assert part1(line_parser(TEST_INPUT, parse=int)) == 186276


def test_part2():
    assert part2(line_parser(TEST_INPUT, parse=int)) == 193050


if __name__ == '__main__':
    LINES = line_parser(get_input(day=1, year=2026), parse=int)
    print(part1(LINES))
    print(part2(LINES))
