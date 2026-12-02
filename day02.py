"""Advent of Code 2026 Day 2 Solution."""

from get_input import get_input, line_parser
import itertools
import collections


def distance(start, stop, seq='roygbv'):
    i_start, i_stop = seq.index(start), seq.index(stop)
    if i_start < i_stop:
        return i_stop - i_start
    return 6 - (i_start - i_stop)


def part1(chars):
    return sum(distance(a, b) for a, b in zip(('r', *chars), chars))


def part2(chars):
    counts = collections.Counter(chars)
    total = 0
    current = 'r'
    while counts:
        next_char = max(counts.keys(), key=lambda c: distance(current, c))
        total += distance(current, next_char) + ((counts[next_char] - 1) * distance(next_char, next_char))
        del counts[next_char]
        current = next_char
    return total


def test_part1():
    assert part1(list('obbvb')) == 16
    assert part1(list('roygbv')) == 11
    assert part1(list('vbgyor')) == 30
    assert part1(list('vvvvvv')) == 35


def test_part2():
    assert part2(list('rybryb')) == 32
    assert part2(list('vrvbvg')) == 33
    assert part2(list('groovyyoyo')) == 55
    assert part2(list('roygbvroygbvroygbv')) == 103


if __name__ == '__main__':
    LINES = list(get_input(day=2, year=2026).strip())
    print(part1(LINES))
    print(part2(LINES))
