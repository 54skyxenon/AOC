from typing import List
from itertools import combinations


def part_1(lines: List[str]) -> int:
    ans = 0

    for i, line in enumerate(lines):
        indices_top = [j for j, cell in enumerate(line) if cell == '#']
        for top_left, top_right in combinations(indices_top, 2):
            bottom_i = i + top_right - top_left
            if bottom_i < len(lines):
                indices_bottom = set(j for j, cell in enumerate(lines[bottom_i]) if cell == '#')
                if top_left in indices_bottom and top_right in indices_bottom:
                    ans += 1

    return ans


def part_2(lines: List[str]) -> int:
    ans = 0

    for i, line in enumerate(lines):
        for j, cell in enumerate(line):
            for j_right in range(j + 1, len(line)):
                side_length = j_right - j
                indices = []

                for moving_index in range(j, j + side_length):
                    indices.append((i, moving_index))

                for moving_index in range(i, i + side_length):
                    indices.append((moving_index, j_right))

                for moving_index in range(j_right, j, -1):
                    indices.append((i + side_length, moving_index))

                for moving_index in range(i + side_length, i, -1):
                    indices.append((moving_index, j))

                if any(row not in range(len(lines)) or col not in range(len(lines[0])) for row, col in indices):
                    continue

                for displacement in range(side_length):
                    p_1, p_2, p_3, p_4 = indices[displacement], indices[displacement + side_length], indices[displacement + 2 * side_length], indices[displacement + 3 * side_length]
                    if all(lines[p_i][p_j] == '#' for p_i, p_j in [p_1, p_2, p_3, p_4]):
                        ans += 1

    return ans


with open('input/day03.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    print(part_1(lines))
    print(part_2(lines))
