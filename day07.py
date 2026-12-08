"""Advent of Code 2026 Day 7 Solution."""

from get_input import get_input, line_parser
from fractions import Fraction
from numbers import Rational
from collections import defaultdict
from dataclasses import dataclass
import re


@dataclass
class Point:
    x: Fraction
    y: Fraction

    def __str__(self):
        return f"{self.x},{self.y}"

    def __neg__(self):
        return Point(-self.x, -self.y)

    def __add__(self, other):
        if other == 0:
            return self
        return Point(self.x + other.x, self.y + other.y)

    __radd__ = __add__

    def __sub__(self, other):
        return self + -other

    def __mul__(self, k):
        if not isinstance(k, Rational):
            return NotImplemented
        return Point(self.x * k, self.y * k)

    __rmul__ = __mul__


class Solver:
    """Incremental, exact, sparse Gaussian elimination.

    Equations are {var: coef, '': const}, meaning sum(coef * var) + const == 0.
    Coefficients are rationals; the constant may be anything supporting
    addition and scalar multiplication (e.g. a Point, solving x and y at once).

    self.pivots[var] = {free_var: coef, '': const} means
    var == sum(coef * free_var) + const, where no free_var is itself a pivot
    (reduced row echelon form).
    """

    def __init__(self, equations):
        self.pivots = {}
        for eq in equations:
            self.add_equation(eq)

    def add_equation(self, eq):
        row = defaultdict(Fraction)
        for var, coef in eq.items():
            for v, c in self.pivots.get(var, {var: 1}).items():
                row[v] += coef * c

        unknowns = [v for v, c in row.items() if v != '' and c != 0]
        assert unknowns, f"Equation has no unknowns: {eq}"

        # Solve for one unknown: a * var + rest == 0  =>  var == -rest / a.
        var = unknowns[0]
        a = Fraction(row.pop(var))
        expr = defaultdict(int, {v: c * (-1 / a) for v, c in row.items()})

        # Back-substitute into existing pivots to keep them fully reduced.
        for other in self.pivots.values():
            if var not in other:
                continue
            k = other.pop(var)
            for v, c in expr.items():
                other[v] += k * c
                if not other[v]:
                    del other[v]
        self.pivots[var] = expr

    def __getitem__(self, var):
        expr = self.pivots[var]
        free = [v for v in expr if v != '']
        if free:
            raise ValueError(f"{var} is underdetermined; depends on {free}")
        return expr.get('', 0)


def part1(equations):
    return str(Solver(equations)['SHOVEL'])


def part2(equations):
    return str(Solver(equations)['X'])


def parse(line):
    match line:
        case s if (m := re.match(r'(\w+) is at (\d+),(\d+)', s)):
            # 0 = constant - name
            name, x, y = m.groups()
            return {name: -1, '': Point(int(x), int(y))}
        case s if (m := re.match(r'(\w+) is between (\w+) and (\w+)', s)):
            mid, a, b = m.groups()
            assert a != b != mid, f"Cannot be between self: {line}"
            # 0 = 2 * mid - a - b
            # Example: 2 * (10501,13717) - (10623,13546) - (10379,13888) = (0,0)
            return {mid: 2, a: -1, b: -1}
        case s if (m := re.match(r'(\w+) is ([-+]\d+),([-+]\d+) from (\w+)', s)):
            name, dx, dy, ref = m.groups()
            assert name != ref, f"Cannot be from self: {line}"
            # 0 = ref + diff - name
            return {ref: 1, '': Point(int(dx), int(dy)), name: -1}
        case _:
            raise ValueError(f"Unrecognized line: {line}")


TEST_INPUT = '''
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
'''


def test_part1():
    assert part1(line_parser(TEST_INPUT, parse=parse)) == '10185,13797'


if __name__ == '__main__':
    LINES = line_parser(get_input(day=7, year=2026), parse=parse)
    print(part1(LINES))
    print(part2(LINES))
