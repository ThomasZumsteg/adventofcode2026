"""Advent of Code 2026 Day 6 Solution."""

from get_input import get_input, line_parser
import itertools
import collections


def make_grid(connections):
    """Rows of lids, starting from an arbitrary corner and orientation."""
    wires = collections.defaultdict(set)
    for lid, others in connections:
        for other in others:
            wires[lid].add(other)
            wires[other].add(lid)
    corner = next(lid for lid, ws in wires.items() if len(ws) == 2)
    # First row: follow the outer edge (degree < 4) to the next corner.
    row = [corner, next(iter(wires[corner]))]
    while len(wires[row[-1]]) == 3:
        row.append(next(n for n in wires[row[-1]]
                        if n != row[-2] and len(wires[n]) < 4))
    # Once a row is seen, each lid's only unseen neighbour is the one below.
    grid, seen = [row], set(row)
    while row := [n for p in row for n in wires[p] - seen]:
        assert len(row) == len(grid[0]), "Not a grid"
        seen.update(row)
        grid.append(row)
    return grid


def part1(connections):
    grid = make_grid(connections)
    return grid[len(grid) // 2][len(grid[0]) // 2]


def part2(connections, target=2026, offsets=(47+30j, 29+59j, 56+35j)):
    """Map target to real coordinates, given where lids 1, 2, 3 end up."""
    pos = {lid: complex(r, c) for r, row in enumerate(make_grid(connections))
           for c, lid in enumerate(row)}
    anchors = dict(zip((1, 2, 3), offsets))
    for rot, flip in itertools.product((1, 1j, -1, -1j), (False, True)):
        def transform(z):
            return rot * (z.conjugate() if flip else z)
        shift = anchors[1] - transform(pos[1])
        if all(transform(pos[lid]) + shift == o for lid, o in anchors.items()):
            t = transform(pos[target]) + shift
            return f"{int(t.real)},{int(t.imag)}"
    raise ValueError("No grid orientation matches the offsets")


def parse(line):
    lid, connections = line.split('-')
    return (int(lid), [int(c) for c in connections.split(',')])


TEST_INPUT = '''
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
'''


def test_part1():
    assert part1(line_parser(TEST_INPUT, parse=parse)) == 6


def test_part2():
    assert part2(line_parser(TEST_INPUT, parse=parse), offsets=(11+20j, 10+22j, 12+20j), target=7) == "12,22"


if __name__ == '__main__':
    LINES = line_parser(get_input(day=6, year=2026), parse=parse)
    print(part1(LINES))
    print(part2(LINES))
