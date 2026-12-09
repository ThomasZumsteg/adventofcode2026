"""Advent of Code 2026 Day 3 Solution."""

from get_input import get_input
from itertools import combinations


def count_squares(trees, axis_only=False):
    # For each pair a < b, build the square on one side of edge ab. Requiring a
    # to be the smallest corner counts each square exactly once.
    points = sorted(trees)
    count = 0
    for (ar, ac), (br, bc) in combinations(points, 2):
        if axis_only and ar != br and ac != bc:
            continue
        dr, dc = bc - ac, ar - br  # edge ab rotated 90 degrees
        c = (ar + dr, ac + dc)
        d = (br + dr, bc + dc)
        if not (c >= (ar, ac) and d >= (ar, ac) and c in trees and d in trees):
            continue
        count += 1
    return count


def part1(trees):
    # Grid aligned squares have an edge that is purely horizontal or vertical
    return count_squares(trees, axis_only=True)


def part2(trees):
    return count_squares(trees)


def parse(lines):
    return {
        (r, c)
        for r, row in enumerate(lines.strip().split('\n'))
        for c, char in enumerate(row)
        if char == '#'
    }


TEST_INPUT_1 = '''
#...#
.....
.....
.....
#...#
'''

TEST_INPUT_2 = '''
#.###
.##.#
##.##
.#.#.
.##.#
'''

TEST_INPUT_3 = '''
#####
#####
#####
#####
#####
'''

TEST_INPUT_4 = '''
#.#.#
.....
#.#.#
.....
#.#.#
'''


def test_part1():
    assert part1(parse(TEST_INPUT_1)) == 1
    assert part1(parse(TEST_INPUT_2)) == 1
    assert part1(parse(TEST_INPUT_3)) == 30
    assert part1(parse(TEST_INPUT_4)) == 5


def test_part2():
    assert part2(parse(TEST_INPUT_1)) == 1
    assert part2(parse(TEST_INPUT_2)) == 5
    assert part2(parse(TEST_INPUT_4)) == 6


if __name__ == '__main__':
    LINES = parse(get_input(day=3, year=2026))
    print(part1(LINES))
    print(part2(LINES))
