from typing import List, Callable, Tuple
from itertools import batched, groupby, product
from functools import cache
from heapq import heappop, heappush

Checker = Callable[[str, int, int], bool]
Point = Tuple[int, int]
TARGET_DEPTH = 9


def part_1(lines: List[str]) -> int | float:
    content = [list(group) for blank, group in groupby(lines, key=lambda line: not line) if not blank]

    map_recursive = dict()
    map_mundane = dict()
    for room, recursive, mundane in batched(content, 3):
        map_recursive[room[0][6]] = recursive
        map_mundane[room[0][6]] = mundane

    def at_left(room: str, r: int, c: int) -> bool:
        return map_mundane[room][r][c] == '.' and c == 0

    def at_right(room: str, r: int, c: int) -> bool:
        return map_mundane[room][r][c] == '.' and c == len(map_mundane[room]) - 1

    def at_top(room: str, r: int, c: int) -> bool:
        return map_mundane[room][r][c] == '.' and r == 0

    def at_bottom(room: str, r: int, c: int) -> bool:
        return map_mundane[room][r][c] == '.' and r == len(map_mundane[room]) - 1

    def judge_direction(point_1: Point, point_2: Point) -> Checker:
        if point_1[0] + 1 == point_2[0]:
            return at_bottom
        elif point_1[0] - 1 == point_2[0]:
            return at_top
        elif point_1[1] + 1 == point_2[1]:
            return at_right
        else:
            return at_left

    def displacement(point_1: Point, point_2: Point) -> int:
        return abs(point_1[0] - point_2[0]) + abs(point_1[1] - point_2[1])

    @cache
    def count_recursive(room: str, depth: int, start_check: Checker, end_check: Checker) -> int | float:
        def compute_cost(parent: Point, curr: Point, neighbor: Point) -> int | float:
            incoming = start_check if parent == (-1, -1) else judge_direction(curr, parent)
            outgoing = end_check if neighbor == (-1, -1) else judge_direction(curr, neighbor)
            expansion_room = map_recursive[room][curr[0]][curr[1]]

            if depth < TARGET_DEPTH:
                return count_recursive(expansion_room, depth + 1, incoming, outgoing)
            else:
                return 1

        grid = map_mundane[room]
        n = len(grid)

        start = next((r, c) for r, c in product(range(n), range(n)) if start_check(room, r, c))
        end = next((r, c) for r, c in product(range(n), range(n)) if end_check(room, r, c))

        a_star = []
        heappush(a_star, (displacement(start, end), 0, (-1, -1), start))
        visited = set([start])

        while a_star:
            _heuristic, dist, parent, (r, c) = heappop(a_star)

            if (r, c) == end:
                return dist + compute_cost(parent, (r, c), (-1, -1))

            for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                # Must be: in bounds, crossable at the deepest level, not visited, and not lead to a dead end
                if nr in range(n) \
                        and nc in range(n) \
                        and (depth < TARGET_DEPTH or grid[nr][nc] == '.') \
                        and (nr, nc) not in visited \
                        and (cost := compute_cost(parent, (r, c), (nr, nc))) < float('inf'):
                    visited.add((nr, nc))
                    heappush(a_star, (displacement((nr, nc), end), dist + cost, (r, c), (nr, nc)))

        return float('inf')

    return count_recursive('T', 0, at_left, at_right) - 1


def part_2(_: List[str]) -> str:
    return 'Enjoy your star!'


with open('input/day12.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    print(part_1(lines))
    print(part_2(lines))
