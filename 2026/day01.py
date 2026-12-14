from typing import List
from collections import Counter
from math import prod


def part_1(nums: List[int]) -> int:
    top = Counter(nums).most_common()
    return prod(item[0] for item in top[:3])


def part_2(nums: List[int]) -> int:
    top = Counter(nums).most_common()
    return prod(item[0] for item in top[-3:])


with open('input/day01.txt') as f:
    lines = [int(line.rstrip('\n')) for line in f.readlines()]
    print(part_1(lines))
    print(part_2(lines))
