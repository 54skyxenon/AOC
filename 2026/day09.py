from typing import List, Optional
from itertools import product
from sys import setrecursionlimit
from collections import deque
from copy import deepcopy

setrecursionlimit(40000)

KNOWN_SHAPES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
RIGHT = {'-', 'F', 'L'}
LEFT = {'-', '7', 'J'}
UP = {'|', 'L', 'J'}
DOWN = {'|', 'F', '7'}


def can_connect_left(shape: str) -> bool:
    return shape not in {'|', 'F', 'L', '#'}


def can_connect_right(shape: str) -> bool:
    return shape not in {'|', '7', 'J', '#'}


def can_connect_up(shape: str) -> bool:
    return shape not in {'-', 'F', '7', '#'}


def can_connect_down(shape: str) -> bool:
    return shape not in {'-', 'L', 'J', '#'}


def works_for_it(r: int, c: int, grid: List[List[str]], shape: str) -> bool:
    if shape == '|':
        return not (r == 0 or r == len(grid) - 1 or not can_connect_down(grid[r - 1][c]) or not can_connect_up(grid[r + 1][c]))
    elif shape == '-':
        return not (c == 0 or c == len(grid[0]) - 1 or not can_connect_right(grid[r][c - 1]) or not can_connect_left(grid[r][c + 1]))
    elif shape == 'F':
        return not (r == len(grid) - 1 or c == len(grid[0]) - 1 or not can_connect_left(grid[r][c + 1]) or not can_connect_up(grid[r + 1][c]))
    elif shape == '7':
        return not (r == len(grid) - 1 or c == 0 or not can_connect_right(grid[r][c - 1]) or not can_connect_up(grid[r + 1][c]))
    elif shape == 'L':
        return not (r == 0 or c == len(grid[0]) - 1 or not can_connect_left(grid[r][c + 1]) or not can_connect_down(grid[r - 1][c]))
    elif shape == 'J':
        return not (r == 0 or c == 0 or not can_connect_right(grid[r][c - 1]) or not can_connect_down(grid[r - 1][c]))
    else:
        raise ValueError(f'Invalid shape: {shape}')


def works_for_neighbors(r: int, c: int, grid: List[List[str]], proposed_shape: str) -> bool:
    candidates = set(KNOWN_SHAPES.keys())

    if r > 0 and grid[r - 1][c] in DOWN:
        candidates &= UP

    if c > 0 and grid[r][c - 1] in RIGHT:
        candidates &= LEFT

    if r < len(grid) - 1 and grid[r + 1][c] in UP:
        candidates &= DOWN

    if c < len(grid[0]) - 1 and grid[r][c + 1] in LEFT:
        candidates &= RIGHT

    return proposed_shape in candidates


def microseconds(grid: List[List[str]]) -> int:
    n, m = len(grid), len(grid[0])
    duration = 0

    for r, c in product(range(n), range(m)):
        if grid[r][c] in KNOWN_SHAPES:
            duration += KNOWN_SHAPES[grid[r][c]] * (1 + r + 1000 * c)

    return duration


def get_known_grid(grid: List[str]) -> List[List[str]]:
    n, m = len(grid), len(grid[0])
    grid_chars = [list(row) for row in grid]
    unknown = [(r, c) for r, c in product(range(n), range(m)) if grid_chars[r][c] == '.']

    while unknown:
        new_unknown = []
        progress = False

        for r, c in unknown:
            candidates = [shape for shape in KNOWN_SHAPES if works_for_it(r, c, grid_chars, shape) and works_for_neighbors(r, c, grid_chars, shape)]
            if len(candidates) == 1:
                grid_chars[r][c] = candidates[0]
                progress = True
            else:
                new_unknown.append((r, c))

        if not progress:
            break

        unknown = new_unknown

    return grid_chars


def is_closed_loop(grid: List[List[str]]) -> bool:
    start = None
    n, m = len(grid), len(grid[0])
    for r, c in product(range(n), range(m)):
        if grid[r][c] != '#':
            start = (r, c)

    assert start is not None
    bfs = deque([start])
    visited = set([start])
    while bfs:
        r, c = bfs.popleft()

        if grid[r][c] == '.':
            for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] != '#' and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    bfs.append((nr, nc))
        else:
            if grid[r][c] in LEFT and c > 0 and (r, c - 1) not in visited:
                visited.add((r, c - 1))
                bfs.append((r, c - 1))
            if grid[r][c] in RIGHT and c < len(grid[0]) - 1 and (r, c + 1) not in visited:
                visited.add((r, c + 1))
                bfs.append((r, c + 1))
            if grid[r][c] in UP and r > 0 and (r - 1, c) not in visited:
                visited.add((r - 1, c))
                bfs.append((r - 1, c))
            if grid[r][c] in DOWN and r < len(grid) - 1 and (r + 1, c) not in visited:
                visited.add((r + 1, c))
                bfs.append((r + 1, c))

    blocked = sum(row.count('#') for row in grid)
    return n * m - blocked == len(visited)


def part_1(grid: List[str]) -> int:
    grid_chars = get_known_grid(grid)
    return microseconds(grid_chars)


def part_2(grid: List[str]) -> Optional[int]:
    grid_chars = get_known_grid(grid)

    def dfs(partial_grid: List[List[str]], r: int, c: int) -> Optional[int]:
        if r == len(partial_grid):
            return microseconds(partial_grid)

        next_point = (r + 1, 0) if c == len(partial_grid[0]) - 1 else (r, c + 1)
        if partial_grid[r][c] != '.':
            return dfs(partial_grid, *next_point)

        candidates = [shape for shape in KNOWN_SHAPES if works_for_it(r, c, partial_grid, shape) and works_for_neighbors(r, c, partial_grid, shape)]

        for candidate in candidates:
            prev_grid = deepcopy(partial_grid)

            partial_grid[r][c] = candidate
            autocomplete = get_known_grid([''.join(row) for row in partial_grid])
            if is_closed_loop(autocomplete):
                result = dfs([list(row) for row in autocomplete], *next_point)
                if result is not None:
                    return result

            partial_grid = prev_grid

        return None

    return dfs(grid_chars, 0, 0)


with open('input/day09.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    print(part_1(lines))

    # ~2 minutes
    print(part_2(lines))
