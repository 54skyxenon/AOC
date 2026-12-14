from typing import List, Tuple, Optional

Numeric = int | float
Interval = Tuple[Numeric, Numeric]


def merge_intervals(intervals: List[Interval]) -> List[Interval]:
    merged = []

    for start, end in sorted(intervals):
        if not merged or merged[-1][-1] + 1 < start:
            merged.append((start, end))
        else:
            merged[-1] = (merged[-1][0], max(merged[-1][-1], end))

    return merged


def intersection(a: Interval, b: Interval) -> Optional[Interval]:
    c = (max(a[0], b[0]), min(a[1], b[1]))
    return c if c[0] <= c[1] else None


def part_1(lines: List[str]) -> int:
    acc = 2026

    for line in lines:
        rhs = line.split(' = ')[1]
        if 'if' in rhs:
            expr, condition = rhs.split(' if ')
            if eval(condition.replace('acc', str(acc))):
                acc = eval(expr.replace('acc', str(acc)))
        else:
            acc = eval(rhs.replace('acc', str(acc)))

    return acc


def part_2(lines: List[str]) -> Numeric:
    intervals = [(2026, 2026)]

    for line in reversed(lines):
        rhs = line.split(' = ')[1]
        new_intervals = []

        for start, end in intervals:
            if '>' in rhs:
                expr, threshold = rhs.split(' if acc > ')
                threshold = int(threshold)

                if '+' in expr:
                    operand = int(expr.split(' + ')[1])
                    if_path = intersection((threshold + operand + 1, float('inf')), (start, end))
                    else_path = intersection((float('-inf'), threshold), (start, end))

                    if if_path is not None:
                        new_intervals.append((if_path[0] - operand, if_path[1] - operand))

                    if else_path is not None:
                        new_intervals.append(else_path)
                else:
                    operand = int(expr.split(' - ')[0])
                    if_path = intersection((float('-inf'), operand - threshold - 1), (start, end))
                    else_path = intersection((float('-inf'), threshold), (start, end))

                    if if_path is not None:
                        new_intervals.append((operand - if_path[1], operand - if_path[0]))

                    if else_path is not None:
                        new_intervals.append(else_path)
            elif '<' in rhs:
                expr, threshold = rhs.split(' if acc < ')
                threshold = int(threshold)

                if '+' in expr:
                    operand = int(expr.split(' + ')[1])
                    if_path = intersection((float('-inf'), threshold + operand - 1), (start, end))
                    else_path = intersection((threshold, float('inf')), (start, end))

                    if if_path is not None:
                        new_intervals.append((if_path[0] - operand, if_path[1] - operand))

                    if else_path is not None:
                        new_intervals.append(else_path)
                else:
                    operand = int(expr.split(' - ')[0])
                    if_path = intersection((operand - threshold + 1, float('inf')), (start, end))
                    else_path = intersection((threshold, float('inf')), (start, end))

                    if if_path is not None:
                        new_intervals.append((operand - if_path[1], operand - if_path[0]))

                    if else_path is not None:
                        new_intervals.append(else_path)
            else:
                if '+' in rhs:
                    operand = int(rhs.split(' + ')[1])
                    new_intervals.append((start - operand, end - operand))
                else:
                    operand = int(rhs.split(' - ')[0])
                    new_intervals.append((operand - end, operand - start))

        intervals = merge_intervals(new_intervals)

    return sum(end - start + 1 for start, end in intervals)


with open('input/day11.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    print(part_1(lines))
    print(part_2(lines))
