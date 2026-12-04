"""Advent of Code 2026 Day 4 Solution."""

from get_input import get_input, line_parser


def period(line):
    """Smallest repeat length consistent with the line, treating '?' as a wildcard."""
    for size in range(1, len(line)):
        if all(len(set(line[o::size].replace('?', ''))) < 2 for o in range(size)):
            return size
    return len(line)


def part1(lines):
    return sum(period(line) for line in lines)


def part2(lines):
    return period(''.join(lines))


TEST_INPUT_1 = '''
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
'''


TEST_INPUT_2 = '''
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
'''


def test_part1():
    assert part1(line_parser(TEST_INPUT_1, parse=str)) == 16
    assert part1(['ry?g']) == 4


def test_part2():
    assert part2(line_parser(TEST_INPUT_2, parse=str)) == 16


if __name__ == '__main__':
    LINES = line_parser(get_input(day=4, year=2026), parse=str)
    print(part1(LINES))
    print(part2(LINES))
