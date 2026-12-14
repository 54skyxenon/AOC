from typing import List, Tuple, Dict, FrozenSet
from itertools import groupby, product
from collections import deque
from heapq import heappush, heappop


def parse_to_grids(lines: List[str]) -> List[List[str]]:
    return [list(grid) for blank, grid in groupby(lines, lambda line: not line.strip()) if not blank]


def part_1(lines: List[str]) -> int:
    answer = 1

    for grid in parse_to_grids(lines):
        n, m = len(grid), len(grid[0])
        grid_answer = 0

        for start_r, start_c in product(range(n), range(m)):
            if grid[start_r][start_c] == '@':
                visited = set([(start_r, start_c)])
                bfs = deque([(start_r, start_c, 0)])

                while bfs:
                    r, c, depth = bfs.popleft()

                    if grid[r][c] == 'S':
                        grid_answer += depth
                        break

                    for nr, nc in [(r + 1, c), (r - 1, c), (r, c - 1), (r, c + 1)]:
                        if (nr, nc) not in visited and grid[nr][nc] != '#':
                            visited.add((nr, nc))
                            bfs.append((nr, nc, depth + 1))

        answer *= grid_answer

    return answer


def get_dist_from_S(grid: List[str]) -> Dict[Tuple[int, int], int]:
    n, m = len(grid), len(grid[0])
    dist = dict()

    for start_r, start_c in product(range(n), range(m)):
        if grid[start_r][start_c] == 'S':
            dist[(start_r, start_c)] = 0
            bfs = deque([(start_r, start_c, 0)])

            while bfs:
                r, c, depth = bfs.popleft()
                for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                    if (nr, nc) not in dist and grid[nr][nc] != '#':
                        dist[(nr, nc)] = depth + 1
                        bfs.append((nr, nc, depth + 1))

    return dist


def part_2(lines: List[str]) -> int:
    answer = 1

    for grid in parse_to_grids(lines):
        n, m = len(grid), len(grid[0])
        dist = get_dist_from_S(grid)

        def heuristic(positions: FrozenSet[Tuple[int, int]]) -> int:
            return max(dist[position] for position in positions)

        initial_positions = frozenset((r, c) for r, c in product(range(n), range(m)) if grid[r][c] == '@')
        a_star = [(heuristic(initial_positions), 0, initial_positions)]
        visited = set([initial_positions])

        while a_star:
            _heuristic, depth, positions = heappop(a_star)

            if all(grid[r][c] == 'S' for r, c in positions):
                answer *= depth
                break

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                mapped = frozenset((r + dr, c + dc) if grid[r + dr][c + dc] != '#' else (r, c) for r, c in positions)
                if mapped not in visited:
                    visited.add(mapped)
                    heappush(a_star, (heuristic(mapped) + depth, depth + 1, mapped))

    return answer


with open('input/day10.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    print(part_1(lines))
    print(part_2(lines))
