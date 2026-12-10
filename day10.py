"""Advent of Code 2026 Day 10 Solution."""

from get_input import get_input
from collections import deque
import itertools
import heapq

DIRECTIONS = (+1+0j, -1+0j, +0+1j, +0-1j)


def shelter_distances(maze):
    """BFS from every shelter: path distance from each open cell to its nearest shelter."""
    dist = {p: 0 for p, v in maze.items() if v == 'S'}
    queue = deque(dist)
    while queue:
        p = queue.popleft()
        for d in DIRECTIONS:
            q = p + d
            if q not in dist and maze.get(q, '#') != '#':
                dist[q] = dist[p] + 1
                queue.append(q)
    return dist


def part1(puzzle):
    totals = 1
    for maze, robots in puzzle:
        dist = shelter_distances(maze)
        totals *= sum(dist[r] for r in robots)
    return totals


def part2(puzzle):
    totals = 1
    for maze, robots in puzzle:
        dist = shelter_distances(maze)
        # A*: one broadcast moves each robot at most one step closer, so the
        # farthest robot's distance is an admissible, consistent heuristic.
        counter = itertools.count()
        state = frozenset(robots)
        queue = [(max(dist[r] for r in state), 0, next(counter), state)]
        seen = set()
        while queue:
            f, moves, _, state = heapq.heappop(queue)
            if f == moves:  # heuristic is 0: every robot is on a shelter
                break
            if state in seen:
                continue
            seen.add(state)
            for d in DIRECTIONS:
                new = frozenset(r if maze[r + d] == '#' else r + d for r in state)
                if new != state and new not in seen:
                    h = max(dist[r] for r in new)
                    heapq.heappush(queue, (moves + 1 + h, moves + 1, next(counter), new))
        else:
            raise ValueError("Region has no solution")
        totals *= moves
    return totals


def parse(text):
    """Return a list of (maze, robots) per region; robot cells are marked as open path."""
    regions = []
    for stage in text.strip().split('\n\n'):
        maze, robots = {}, []
        for r, row in enumerate(stage.strip().split('\n')):
            for c, char in enumerate(row):
                if char == '@':
                    robots.append(complex(r, c))
                    char = '.'
                maze[complex(r, c)] = char
        regions.append((maze, robots))
    return regions


TEST_INPUT_1 = '''
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
'''


def test_part1():
    assert part1(parse(TEST_INPUT_1)) == 48384


def test_part2():
    assert part2(parse(TEST_INPUT_1)) == 21 * 16 * 34


if __name__ == '__main__':
    PUZZLE = parse(get_input(day=10, year=2026))
    print(part1(PUZZLE))
    print(part2(PUZZLE))
