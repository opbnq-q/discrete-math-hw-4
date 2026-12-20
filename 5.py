from itertools import combinations
from subprocess import run

hidden = [1, 2, 3, 4, 5, 9, 13]
clues = {6: 3, 7: 1, 8: 1, 10: 1, 11: 0, 12: 0, 14: 1, 15: 0, 16: 0}


def check(numbers, blocked=()):
    clauses = [[-cell] for cell in clues]
    for cell, count in numbers.items():
        row, col = divmod(cell - 1, 4)
        near = [x for x in hidden if abs((x - 1) // 4 - row) <= 1
                and abs((x - 1) % 4 - col) <= 1]
        clauses.extend(combinations([-x for x in near], count + 1))
        clauses.extend(combinations(near, len(near) - count + 1))
    if blocked:
        clauses.append([-x if x in blocked else x for x in hidden])
    lines = [f'p cnf 16 {len(clauses)}']
    lines.extend(' '.join(map(str, clause)) + ' 0' for clause in clauses)
    data = '\n'.join(lines) + '\n'
    print(data, end='')
    result = run(['z3', '-dimacs', '-in'], input=data, text=True, capture_output=True, check=True)
    print(result.stdout)


check(clues)
check(clues, [1, 3, 9])
check(clues | {10: 0})
