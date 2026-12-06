# https://adventofcode.com/2022/day/10

from typing import List


def solve(lines: List[str]) -> None:
    lines.extend(['noop'] * (240 - len(lines)))
    past = []

    answers = dict()
    grid = [['.' for _ in range(40)] for _ in range(6)]

    for cycle, line in enumerate(lines):
        tokens = line.split()

        if tokens[0] == 'addx':
            past.append((cycle, 2, int(tokens[1])))
        else:
            past.append((cycle, 1, 0))

        applicable = []
        for t, wait, delta in past:
            settles = t + wait if not applicable else max(t + wait, applicable[-1][1] + wait)
            if settles <= cycle:
                applicable.append((delta, settles))

        x = 1 + sum(delta for delta, _ in applicable)
        row, column = divmod(cycle, 40)

        if column in [x - 1, x, x + 1]:
            grid[row][column] = '#'

        if cycle + 1 in [20, 60, 100, 140, 180, 220]:
            answers[cycle + 1] = x

    # Part 1
    print(sum(cycle * value for cycle, value in answers.items()))

    # Part 2
    for grid_row in grid:
        print(''.join(grid_row))


with open('input/day10.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    solve(lines)
