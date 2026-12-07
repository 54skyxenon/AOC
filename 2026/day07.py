from typing import List
import z3


def resolve(lines: List[str]) -> z3.ModelRef:
    solver = z3.Solver()

    for line in lines:
        if ' is at ' in line:
            symbol, coordinate = line.split(' is at ')
            symbol_x, symbol_y = z3.Ints(f'{symbol}_x {symbol}_y')
            x, y = map(int, coordinate.split(','))
            solver.add(symbol_x == x, symbol_y == y)
        elif 'from' in line:
            target, _, offset, _, reference = line.split()
            offset_x, offset_y = map(int, offset.split(','))
            target_x, target_y = z3.Ints(f'{target}_x {target}_y')
            reference_x, reference_y = z3.Ints(f'{reference}_x {reference}_y')
            solver.add(reference_x + offset_x == target_x, reference_y + offset_y == target_y)
        else:
            target, _, _, reference_1, _, reference_2 = line.split()
            target_x, target_y = z3.Ints(f'{target}_x {target}_y')
            reference_1_x, reference_1_y = z3.Ints(f'{reference_1}_x {reference_1}_y')
            reference_2_x, reference_2_y = z3.Ints(f'{reference_2}_x {reference_2}_y')
            solver.add(reference_1_x + reference_2_x == 2 * target_x, reference_1_y + reference_2_y == 2 * target_y)

    if solver.check() == z3.sat:
        return solver.model()

    raise ValueError('Bad input!')


with open('input/day07.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    model = resolve(lines)
    part_1 = f"{model[z3.Int('SHOVEL_x')]},{model[z3.Int('SHOVEL_y')]}"
    print(part_1)
    part_2 = f"{model[z3.Int('X_x')]},{model[z3.Int('X_y')]}"
    print(part_2)
