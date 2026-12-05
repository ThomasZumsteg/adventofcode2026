"""Advent of Code 2026 Day 5 Solution."""

from get_input import get_input, line_parser


def part1(buttons):
    seen, frontier = set(), {0}
    for _ in range(3):
        frontier = {button(state) for state in frontier for button in buttons} - seen
        if not frontier:
            break
        seen |= frontier
    return sum(seen)


def part2(buttons):
    seen, frontier = set(), {0}
    while frontier:
        frontier = {new for state in frontier for button in buttons
                    if (new := button(state)) < int(10**4)} - seen
        seen |= frontier
    return sum(seen)


def parse(button):
    match button.removeprefix('[').removesuffix(']'):
        case 'bksp':
            return lambda i: i // 10
        case 'oct':
            return lambda i: int(f'{i:o}')
        case b if '->' in b:
            n, m = b.split('->')
            return lambda i: int(str(i).replace(n, m))
        case b if b[0] == '*':
            k = int(b[1:])
            return lambda i: i * k
        case b if b[0] == '/':
            k = int(b[1:])
            return lambda i: i // k
        case b:
            k = int(b)
            return lambda i: i * 10 + k


TEST_INPUT = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''


def test_part1():
    assert part1(line_parser(TEST_INPUT, parse=parse, seperator=' ')) == 4268


def test_part2():
    assert part2(line_parser(TEST_INPUT, parse=parse, seperator=' ')) == 35332647


if __name__ == '__main__':
    BUTTONS = line_parser(get_input(day=5, year=2026), parse=parse, seperator=' ')
    print(part1(BUTTONS))
    print(part2(BUTTONS))
