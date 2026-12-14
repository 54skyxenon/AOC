from typing import List
from itertools import batched


def can_satisfy_at(segments: List[str], i: int) -> bool:
    must_satisfy = set()
    for segment in segments:
        if i < len(segment) and segment[i] != '?':
            must_satisfy.add(segment[i])
    return len(must_satisfy) <= 1


def least_instructions(barcode: str) -> int:
    for split in range(1, len(barcode) + 1):
        segments = [''.join(part) for part in batched(barcode, split)]
        if all(can_satisfy_at(segments, i) for i in range(split)):
            return split
    raise ValueError(f'Invalid barcode: {barcode}')


def part_1(lines: List[str]) -> int:
    return sum(map(least_instructions, lines))


def part_2(lines: List[str]) -> int:
    return least_instructions(''.join(lines))


with open('input/day04.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    print(part_1(lines))
    print(part_2(lines))
