"""Advent of Code 2026 Day 5 Solution."""

from get_input import get_input, line_parser
import itertools


def update(state, button, max_value=int(10**4)):
    match button:
        case ('*', a):
            new_state = state * a
        case ('/', a):
            new_state = state // a
        case (a, '->', b):
            new_state = int(str(state).replace(a, b))
        case ('bksp',):
            new_state = state // 10
        case ('oct',):
            new_state = int(format(state, 'o'))
        case (a,):
            if state == 0:
                new_state = a
            else:
                new_state = state * 10 + a
    if new_state >= max_value:
        return state
    return new_state


def part1(buttons):
    seen = set()
    for buttons in (combo for combo in itertools.product(buttons, repeat=3)):
        state = 0
        for button in buttons:
            state = update(state, button)
            seen.add(state)
        print(state, buttons)
    return sum(seen)


def part2(buttons):
    queue = [0]
    seen = set()
    while queue:
        state = queue.pop(0)
        if state in seen:
            continue
        seen.add(state)
        queue.extend(update(state, button) for button in buttons)
    return sum(seen)


def parse(field):
    assert field[0] == '[' and field[-1] == ']'
    match field[1:-1]:
        case s if s[0] == '*':
            return ('*', int(s[1:]))
        case s if s[0] == '/':
            return ('/', int(s[1:]))
        case 'bksp':
            return ('bksp', )
        case 'oct':
            return ('oct',)
        case s if '->' in s:
            a, b = s.split('->')
            return (a, '->', b)
        case s:
            return (int(s),)


TEST_INPUT = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''


def test_part1():
    assert part1(line_parser(TEST_INPUT, parse=parse, seperator=' ')) == 4268


def test_part2():
    assert part2(line_parser(TEST_INPUT, parse=parse, seperator=' ')) == 35332647


if __name__ == '__main__':
    LINES = line_parser(get_input(day=5, year=2026), parse=parse, seperator=' ')
    print(part1(LINES))
    print(part2(LINES))
