"""Advent of Code 2026 Day 11 Solution."""

from get_input import get_input, line_parser
import re
import abc
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Interval:
    """Like range(low, high): includes low, excludes high."""
    low: int
    high: int

    def __len__(self):
        return max(0, self.high - self.low)

    def overlap(self, other: Interval):
        return self.low <= other.high and other.low <= self.high

    def merge(self, other: Interval):
        """Merge two intervals."""
        return Interval(min(self.low, other.low), max(self.high, other.high))


@dataclass(frozen=True)
class Add:
    """acc = acc + value"""
    value: int

    def apply(self, acc):
        return acc + self.value

    def reverse(self, iv: Interval) -> Interval:
        """Inputs that apply maps into iv."""
        return Interval(iv.low - self.value, iv.high - self.value)


@dataclass(frozen=True)
class Sub:
    """acc = value - acc"""
    value: int

    def apply(self, acc):
        return self.value - acc

    def reverse(self, iv: Interval) -> Interval:
        """Inputs that apply maps into iv."""
        return Interval(self.value - iv.high + 1, self.value - iv.low + 1)


class Condition(abc.ABC):
    @abc.abstractmethod
    def test(self, acc):
        """Whether the instruction runs for this acc."""

    @abc.abstractmethod
    def passes(self, interval: Interval) -> Interval:
        """Part of interval where test holds."""

    @abc.abstractmethod
    def fails(self, interval: Interval) -> Interval:
        """Part of interval where test fails."""


@dataclass(frozen=True)
class Always(Condition):
    def test(self, acc):
        return True

    def passes(self, interval: Interval) -> Interval:
        return interval

    def fails(self, interval: Interval) -> Interval:
        return Interval(interval.high, interval.high)  # empty


@dataclass(frozen=True)
class Less(Condition):
    limit: int

    def test(self, acc):
        return acc < self.limit

    def passes(self, interval: Interval) -> Interval:
        return Interval(interval.low, min(interval.high, self.limit))

    def fails(self, interval: Interval) -> Interval:
        return Interval(max(interval.low, self.limit), interval.high)


@dataclass(frozen=True)
class Greater(Condition):
    limit: int

    def test(self, acc):
        return acc > self.limit

    def passes(self, interval: Interval) -> Interval:
        return Interval(max(interval.low, self.limit + 1), interval.high)

    def fails(self, interval: Interval) -> Interval:
        return Interval(interval.low, min(interval.high, self.limit + 1))


type Op = Add | Sub


@dataclass(frozen=True)
class Instruction:
    line: str
    op: Op
    cond: Condition

    def call(self, acc):
        """Apply the instruction (part 1)"""
        return self.op.apply(acc) if self.cond.test(acc) else acc

    @classmethod
    def load(cls, line):
        """Build an instruction from a line of input."""
        body = line
        cond = Always()
        if m := re.fullmatch(r'(.+) if acc ([<>]) (-?\d+)', line):
            body, cmp, limit = m.group(1), m.group(2), int(m.group(3))
            cond = Less(limit) if cmp == '<' else Greater(limit)
        if m := re.fullmatch(r'acc = acc \+ (-?\d+)', body):
            op = Add(int(m.group(1)))
        elif m := re.fullmatch(r'acc = (-?\d+) - acc', body):
            op = Sub(int(m.group(1)))
        else:
            raise ValueError(line)
        return cls(line, op, cond)

    def reverse(self, interval: Interval) -> list[Interval]:
        """Return the intervals of inputs that this maps into interval."""
        ran = self.cond.passes(self.op.reverse(interval))  # Reverse the intervals that pass
        skipped = self.cond.fails(interval)  # Parts that fail are passed through
        return [part for part in (ran, skipped) if part]

    def __str__(self):
        return self.line


def part1(puzzle):
    acc = 2026
    for instruction in puzzle:
        acc = instruction.call(acc)
    return acc


def part2(puzzle):
    """Expand the puzzle backwards, tracking intervals that will produce 2026"""
    frontier = [Interval(2026, 2027)]
    for instruction in reversed(puzzle):
        # Smallest starting point to largest starting point
        parts = sorted(part for interval in frontier for part in instruction.reverse(interval))
        # Merge overlapping intervals
        frontier = [parts.pop(0)]
        for part in parts:
            if frontier[-1].overlap(part):
                frontier[-1] = frontier[-1].merge(part)
            else:
                frontier.append(part)
    return sum(len(f) for f in frontier)


TEST_INPUT = '''
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
'''


def test_part1():
    assert part1(line_parser(TEST_INPUT, parse=Instruction.load)) == 3545


def test_part2():
    assert part2(line_parser(TEST_INPUT, parse=Instruction.load)) == 40


if __name__ == '__main__':
    PUZZLE = line_parser(get_input(day=11, year=2026), parse=Instruction.load)
    print(part1(PUZZLE))
    print(part2(PUZZLE))
