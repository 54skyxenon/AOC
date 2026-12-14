from itertools import groupby, permutations


def part_1(program: str) -> int:
    position_of = dict((letter, i) for i, letter in enumerate('roygbv'))
    traveled = 0
    position_mod = 0

    for waypoint in program:
        d = position_of[waypoint] - position_mod if position_of[waypoint] > position_mod else position_of[waypoint] - position_mod + 6
        traveled += d
        position_mod = (position_mod + d) % 6

    return traveled


def part_2(program: str) -> int:
    segments = [''.join(copies) for _letter, copies in groupby(sorted(program))]
    return max(
        part_1(''.join(ordering))
        for ordering in permutations(segments)
    )


with open('input/day02.txt') as f:
    program = f.readlines()[0].rstrip('\n')
    print(part_1(program))
    print(part_2(program))
