# https://adventofcode.com/2022/day/8

from typing import List


def solve(grid: List[List[int]]) -> None:
    visible = 0
    scenic_score = float('-inf')

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            # At the edge, of course it'll be visible
            if r == 0 or r == len(grid) - 1 or c == 0 or c == len(grid[0]) - 1:
                visible += 1
                continue

            cell = grid[r][c]

            row = grid[r]
            if cell > max(row[:c]) or cell > max(row[c + 1:]):
                visible += 1
                continue

            column = [grid[rr][c] for rr in range(len(grid))]
            if cell > max(column[:r]) or cell > max(column[r + 1:]):
                visible += 1
                continue

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            cell = grid[r][c]
            row = grid[r]
            column = [grid[rr][c] for rr in range(len(grid))]

            right = 0
            for cc in range(c + 1, len(grid[0])):
                right += 1
                if grid[r][cc] >= cell:
                    break

            left = 0
            for cc in range(c - 1, -1, -1):
                left += 1
                if grid[r][cc] >= cell:
                    break

            down = 0
            for rr in range(r + 1, len(grid)):
                down += 1
                if grid[rr][c] >= cell:
                    break

            up = 0
            for rr in range(r - 1, -1, -1):
                up += 1
                if grid[rr][c] >= cell:
                    break

            scenic_score = max(scenic_score, right * left * down * up)

    print(f'Part 1 answer: {visible}')
    print(f'Part 2 answer: {scenic_score}')


with open('input/day08.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    grid = [list(map(int, row)) for row in lines]
    solve(grid)
