from subprocess import run

for fixed in [False, True]:
    clauses = [[-5], [12]]
    for i in range(4):
        a = i + 1
        b = a if i < 3 else 5
        d = i + 6
        if fixed:
            t = i + 13
            mask = -5 if i < 3 else 5
            clauses.extend([[-t, a], [-t, mask], [t, -a, -mask]])
            a = t
        clauses.extend([[a, b, -d], [-a, -b, -d], [a, -b, d], [-a, b, d]])
    for a, b, t in [(6, 7, 10), (8, 9, 11), (10, 11, 12)]:
        clauses.extend([[-a, t], [-b, t], [a, b, -t]])
    size = 16 if fixed else 12
    lines = [f'p cnf {size} {len(clauses)}']
    lines.extend(' '.join(map(str, clause)) + ' 0' for clause in clauses)
    data = '\n'.join(lines) + '\n'
    print(data, end='')
    result = run(['z3', '-dimacs', '-in'], input=data, text=True, capture_output=True, check=True)
    print(result.stdout)
