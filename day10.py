"""Advent of Code 2026 Day 10 Solution."""

from get_input import get_input
import itertools
import heapq


def solve_maze(maze, robot):
    queue = [(0, robot)]
    seen = set()
    while queue:
        moves, robot = queue.pop(0)
        if maze[robot] == 'S':
            return moves, robot
        if maze[robot] == '#' or robot in seen:
            continue
        seen.add(robot)
        queue.extend((moves + 1, robot + d) for d in (+1+0j, -1+0j, +0+1j, +0-1j))


def part1(puzzle):
    totals = 1
    for region in puzzle:
        maze = {}
        robots = []
        for key, value in region.items():
            if value == '@':
                robots.append(key)
                maze[key] = '.'
            else:
                maze[key] = value

        total = 0
        for start in robots:
            moves, _ = solve_maze(maze, start)
            total += moves
        totals *= total
    return totals


def part2(puzzle):
    totals = 1
    for n, region in enumerate(puzzle):
        maze = {}
        robots = []
        for key, value in region.items():
            if value == '@':
                robots.append(key)
                maze[key] = '.'
            else:
                maze[key] = value

        # BFS from every shelter: true path distance from each cell to its nearest shelter.
        shelter_dist = {p: 0 for p, v in maze.items() if v == 'S'}
        frontier = list(shelter_dist)
        while frontier:
            next_frontier = []
            for p in frontier:
                for d in (+1+0j, -1+0j, +0+1j, +0-1j):
                    q = p + d
                    if q not in shelter_dist and maze.get(q, '#') != '#':
                        shelter_dist[q] = shelter_dist[p] + 1
                        next_frontier.append(q)
            frontier = next_frontier

        def distance(state):
            """Admissible heuristic: one broadcast moves each robot at most one step closer."""
            return max(shelter_dist[r] for r in state)

        state = {robot: solve_maze(maze, robot)[1] for robot in robots}
        counter = itertools.count()
        queue = [(distance(state), 0, next(counter), state)]
        seen = set()
        solve = None
        while queue:
            _, moves, _, state = heapq.heappop(queue)
            robots = frozenset(state.items())
            if robots in seen:
                continue
            seen.add(robots)
            if all(maze[r] == 'S' for r in state.keys()):
                solve = moves
                break
            for d in (+1+0j, -1+0j, +0+1j, +0-1j):
                new_robots = {}
                for robot, target in state.items():
                    if maze[robot + d] == '#':
                        new_robots[robot] = target
                    else:
                        new_robots[robot + d] = target
                heapq.heappush(queue, (moves + 1 + distance(new_robots), moves + 1, next(counter), new_robots))
        if solve is None:
            raise ValueError(f"Region {n}/{len(puzzle)} took too long to solve")
        print(f"Region {n}/{len(puzzle)}: {solve}")
        totals *= solve
    return totals


def parse(text):
    stages = text.strip().split('\n\n')
    regions = []
    for stage in stages:
        regions.append({
            complex(r, c): char
            for r, row in enumerate(stage.strip().split('\n'))
            for c, char in enumerate(row)
        })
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
