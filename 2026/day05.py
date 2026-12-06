from typing import List
import sys
sys.setrecursionlimit(10000)


def apply_button(operand: int, button: str) -> int:
    if button == 'bksp':
        return operand // 10
    elif button == 'oct':
        return int(f'{operand:o}')
    elif '->' in button:
        before, after = button.split('->')
        return int(''.join(after if c == before else c for c in str(operand)))
    elif button[0] == '/':
        return operand // int(button[1:])
    elif button[0] == '*':
        return operand * int(button[1:])
    else:
        return 10 * operand + int(button)


def part_1(buttons: List[str]) -> int:
    results = set()

    def dfs(result, depth):
        results.add(result)
        if depth < 3:
            for button in buttons:
                dfs(apply_button(result, button), depth + 1)

    dfs(0, 0)
    return sum(results)


def part_2(buttons: List[str]) -> int:
    results = set()

    def dfs(result):
        results.add(result)
        for button in buttons:
            potential_result = apply_button(result, button)
            if potential_result < 10000 and potential_result not in results:
                dfs(potential_result)

    dfs(0)
    return sum(results)


with open('input/day05.txt') as f:
    line = f.readlines()[0].rstrip('\n')
    buttons = [button[1:-1] for button in line.split()]
    print(part_1(buttons))
    print(part_2(buttons))
