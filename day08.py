"""Advent of Code 2026 Day 8 Solution."""

from get_input import get_input
from math import isqrt


def char(seed, loc):
    """Character at 1-based position loc of the grown seed.

    Stage k appends the k characters at positions k..2k-1, reversed, so
    position n + j (j >= 1) is in stage k, the smallest k with
    k(k+1)/2 >= j, at offset o = j - (k-1)k/2 - 1, copying position
    2k-1-o. Each step takes loc to about sqrt(2 * loc), so it's fast.
    """
    n = len(seed)
    while loc > n:
        j = loc - n
        k = (isqrt(8 * j - 7) + 1) // 2  # (k-1)k/2 < j <= k(k+1)/2
        loc = 2 * k - (j - (k - 1) * k // 2)
    return seed[loc - 1]


def part1(puzzle):
    seed, start, length = puzzle
    return ''.join(char(seed, i) for i in range(start, start + length))


def part2(puzzle):
    seed, start, length = puzzle
    start += 100_000_000_000_000
    return ''.join(char(seed, i) for i in range(start, start + length))


def parse(text):
    seed, start, length = text.strip().split('\n')
    return (
        seed.removeprefix('Seed: '),
        int(start.removeprefix('Password start: ')),
        int(length.removeprefix('Password length: ')),
    )


TEST_INPUT = '''
Seed: abcde
Password start: 60
Password length: 8
'''


def test_part1():
    assert part1(parse(TEST_INPUT)) == "dceacbed"


def test_part2():
    assert ''.join(char('abcde', i) for i in range(1, 12)) == 'abcdeacbedc'
    assert part2(parse(TEST_INPUT)) == "edebcaac"


if __name__ == '__main__':
    PUZZLE = parse(get_input(day=8, year=2026))
    print(part1(PUZZLE))
    print(part2(PUZZLE))
