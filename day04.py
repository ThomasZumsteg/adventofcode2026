"""Advent of Code 2026 Day 4 Solution."""

from get_input import get_input, line_parser


def part1(lines):
    total = 0
    for line in lines:
        for size in range(1, len(line)):
            for offset in range(0, size):
                chars = set(line[i] for i in range(offset, len(line), size) if line[i] != '?')
                if len(chars) > 1:
                    break
            else:
                total += size
                break
        else:
            total += len(line)
    return total


def part2(lines):
    code = [c for line in lines for c in line]
    return part1([code])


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
    assert part1(line_parser(TEST_INPUT_1, parse=list)) == 16
    assert part1(['ry?g']) == 4


def test_part2():
    assert part2(line_parser(TEST_INPUT_2, parse=list)) == 16


if __name__ == '__main__':
    LINES = line_parser(get_input(day=4, year=2026), parse=list)
    print(part1(LINES))
    print(part2(LINES))
