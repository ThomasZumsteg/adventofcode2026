"""Advent of Code 2026 Day 3 Solution."""

from get_input import get_input
import itertools


def squares(mapping):
    trees = [k for k, v in mapping.items() if v == '#']
    # For each pair of trees, check if they are the corners of a square
    # AB, AC, AD, BA, BC, BD, CA, CB, CD, DA, DB, DC
    for a, b in itertools.permutations(trees, 2):
        vec = (a - b) * 1j  # Rotate 90 degrees
        c, d = a + vec, b + vec
        if mapping.get(c) != '#' or mapping.get(d) != '#':
            continue
        yield tuple(sorted(set([a, b, c, d]), key=lambda x: (x.real, x.imag)))


def part1(mapping):
    seen = set()
    for square in squares(mapping):
        # Grid aligned squares are only on two rows and two columns
        if len(set(s.real for s in square)) != 2 or len(set(s.imag for s in square)) != 2:
            continue
        seen.add(square)
    return len(seen)


def part2(mapping):
    return len(set(squares(mapping)))


def parse(lines):
    return {
        complex(r, c): char
        for r, row in enumerate(lines.strip().split('\n'))
        for c, char in enumerate(row)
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
