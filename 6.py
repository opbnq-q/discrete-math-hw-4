n, m = map(int, input().split())
rows = [set(map(int, input().split())) for i in range(n)]
valid = True
for i in range(m):
    a, b, x, *r = map(int, input().split())
    ok = 1 <= a <= len(rows) and 1 <= b <= len(rows)
    if ok:
        p, q = rows[a-1], rows[b-1]
        ok = x in p and -x in q and x != 0
        ok &= (p - {x}) | (q - {-x}) == set(r)
    print(i+1, ok)
    valid &= ok
    rows.append(set(r))
print(valid and m > 0 and not rows[-1])
