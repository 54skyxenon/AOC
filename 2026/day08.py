from bisect import bisect_right


def solve(seed: str, start: int, length: int) -> str:
    segments = [[0, len(seed) - 1]]

    while (last_end := segments[-1][-1]) < start + length - 1:
        segments.append([last_end + 1, last_end + len(segments)])

    def char_at(index: int) -> str:
        ptr = bisect_right(segments, [index, float('inf')]) - 1

        if ptr == 0:
            return seed[index]

        width = segments[ptr][1] - segments[ptr][0] + 1
        responsible = [width - 1, width - 1 + width - 1]
        return char_at(responsible[-1] - (index - segments[ptr][0]))

    return ''.join(char_at(i) for i in range(start - 1, start + length - 1))


def part_1(seed: str, start: int, length: int) -> str:
    return solve(seed, start, length)


def part_2(seed: str, start: int, length: int) -> str:
    return solve(seed, start + 100000000000000, length)


with open('input/day08.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])
    print(part_1(seed, start, length))
    print(part_2(seed, start, length))
