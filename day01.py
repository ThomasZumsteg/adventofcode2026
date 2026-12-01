"""Advent of Code 2026 Day 1 Solution."""

from get_input import get_input, line_parser
from collections import Counter


def part1(ids, reverse=True):
    counts = Counter(ids)
    counts = sorted(counts.items(), key=lambda x: x[1], reverse=reverse)
    return counts[0][0] * counts[1][0] * counts[2][0]

def part2(lines):
    return part1(lines, reverse=False)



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
