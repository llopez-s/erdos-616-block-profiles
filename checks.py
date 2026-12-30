"""Finite diagnostics for the block bounds. Python 3.10+, standard library.

All grids use integer scaling. There is no exhaustive claim outside the
printed domains. Run without -O so that all assertions are enabled.
"""

from itertools import combinations, combinations_with_replacement, product
from math import comb
from random import Random


def arcs():
    count = 0
    for n in range(1, 21):
        for entries in combinations_with_replacement(range(n + 1), 4):
            total = sum(entries)
            if total > 3 * n:
                continue
            width = max(max(entries), (total + 2) // 3)
            assert width <= n
            start = 0
            points = []
            for k in entries:
                group = {(start + x) % width for x in range(k)}
                assert len(group) == k
                points.append(group)
                start += k
            assert not set.intersection(*points)
            assert total - len(set.union(*points)) == min(
                2 * total // 3, total - max(entries)
            )
            count += 1
    print("four arcs, sorted entries, 1 <= block size <= 20:", count)


def two_copy(n):
    count = 0
    for x, y in product(range(n + 1), repeat=2):
        a = max(x + y - n, 0)
        for z in range(n - (a + 1) // 2 + 1):
            lhs = min(6 * (x + y), 6 * (x + z), 6 * (y + z), 4 * (x + y) + 2 * z)
            rhs = 3 * a + 6 * max(x + z - n, 0) + 6 * max(y + z - n, 0)
            assert lhs >= rhs
            count += 1
    print("two-copy comparisons on mesh 1/%d:" % n, count)


def transition(n):
    # z and y in units of 1/n, M=m/n. Multiply D and L by m*n.
    count = bad = 0
    phi = lambda z: min(2 * z, n)
    b6 = lambda z: max(7 * z - 6 * n, 0)
    for m in range(2 * n, 3 * n + 1):
        for z in range(n + 1):
            for y in range(n - (z * n + m - 1) // m + 1):
                D = (m - n) * z - m * max(z + y - n, 0)
                R6 = m * (phi(y) - phi(z) - b6(y)) + 4 * D
                L = m * (y - phi(z)) + z * n + 4 * D
                assert min(D, R6, L) >= 0
                assert 2 * m * max(2 * z - 3 * y, 0) <= b6(z) * m + 8 * D
                assert m * phi(y) >= m * y + z * n - D
                assert m * phi(y) <= m * (phi(z) if z + y > n else 0) + 2 * L
                bad += 2 * m * max(2 * z - 3 * y, 0) > 8 * D
                count += 1
    assert bad > 0
    print("potential and support estimates on mesh 1/%d:" % n, count)
    print("failures after deleting b(z) in the share estimate:", bad)


def cycle():
    # Multiply the discrete potential inequality by 900.
    count = bad = 0
    for n in range(60, 151):
        b = lambda j: 15 * max(73 * j - 60 * n, 0)
        P = lambda j: min(460 * j, 207 * n)
        eps = lambda j: 300 * ((2 * j) % 3)
        for k in [0, *range(60, n + 1)]:
            for d in range((2 * k + 4) // 5, 11 * k // 20 + 1):
                for l in [0, *range(60, n - d + 1)]:
                    D = k - d - max(k + l - n, 0)
                    lhs = 300 * max(2 * k - 3 * l, 0) + eps(l) + b(l)
                    base = b(k) + P(l) - P(k) + 2400 * D
                    assert D >= 0 and lhs <= base + (eps(n - d) if k else 0)
                    bad += lhs > base
                    count += 1
    assert bad > 0
    print("discrete transitions, block sizes 60 to 150:", count)
    print("failures without the exceptional rounding term:", bad)


def cap_loss():
    # c = min(y-p, k+y-n), with k >= .60n. For fixed p,d,l the
    # right side is minimized at the smallest allowed k and y.
    count = negative = missing = 0
    for n in (100, 200, 300):
        k, y = 60 * n // 100, 66 * n // 100
        for p in range(67 * n // 100 + 1):
            y0 = max(y, p)
            for d in range(max(0, (50 * p - n + 99) // 100), (50 * p + n) // 100 + 1):
                Y = n - d
                for l in range(Y + 1):
                    D = p - d - max(p + l - n, 0)
                    lhs = 6 * (2 * Y // 3 - min(p, 2 * l // 3))
                    c = min(y0 - p, k + y0 - n)
                    base = 9 * D + 4 * (y0 - p)
                    assert 3 * p + l <= 3 * n
                    assert lhs <= base + 6 * c
                    negative += D < 0
                    missing += lhs > base
                    count += 1
    assert min(negative, missing) > 0
    print("integer descent, n=100,200,300 (local inequality only):", count)
    print("signed deficits < 0:", negative, "failures after deleting c:", missing)


def round_scaled(numerators, denominator, unit):
    """Preserve the exact sum. At most one output not divisible by unit."""
    goal, rem = divmod(sum(numerators), denominator)
    assert rem == 0
    values = [unit * (x // (denominator * unit)) for x in numerators]
    q, r = divmod(goal - sum(values), unit)
    for i in range(q):
        values[i] += unit
    if r:
        values[q] += r
    assert sum(values) == goal
    assert sum(v % unit != 0 for v in values) <= 1
    assert all(abs(v * denominator - x) <= unit * denominator
               for v, x in zip(values, numerators))
    return values


def capacities():
    rng = Random(616)
    count = lost = 0
    for j in range(1, 21):
        for _ in range(150):
            t = (10**9 + rng.randrange(10**7)) * j
            B = 3 * t + rng.randint(-t // 10000, t // 10000)
            n = [rng.randint(1000, 5000) for _ in range(j - 1)]
            n.append(B - sum(n))
            rng.shuffle(n)
            y = round_scaled([(B - t) * q for q in n], B, 1)
            assert all(66 * q <= 100 * v <= 67 * q for q, v in zip(n, y))
            p = [v if q > 5000 else rng.randint(0, v) for q, v in zip(n, y)]
            assert sum(y) - sum(p) <= 3 * t // 10**6
            off = rng.randint(0, t // 1000)
            target = [(q - 4) * sum(p) - (t - off - 4 * j) * v
                      for q, v in zip(n, p)]
            Y = round_scaled(target, sum(p), 3)
            assert all(0 <= v <= q and 50 * abs(2 * (q - v) - k) <= q
                       for q, v, k in zip(n, Y, p))
            assert sum(2 * v // 3 for v in Y) == 2 * sum(Y) // 3
            basic = round_scaled(target, sum(p), 1)
            lost += sum(2 * v // 3 for v in basic) < 2 * sum(basic) // 3
            count += 1
    assert lost > 0
    print("large-block rounding tests with fixed seed:", count)
    print("ordinary rounding lost one or more units:", lost)


def sharpness():
    # Directly enumerate every unordered quadruple of distinct omissions
    # at t = 1, 2, 3. Five or more edges are handled in the manuscript.
    for t in (1, 2, 3):
        n = 3 * t + 1
        all_points = (1 << n) - 1
        traces = [all_points ^ sum(1 << x for x in S)
                  for S in combinations(range(n), t)]
        least = min((a | b | c | d).bit_count()
                    for a, b, c, d in combinations(traces, 4)
                    if a & b & c & d == 0)
        r = (16 * t + 2) // 3
        assert least + 4 * (r - 2 * t - 1) == 3 * r - 2
        assert least + 4 * (r - 1 - 2 * t - 1) == 3 * (r - 1) - 3
        print("t=%d, quadruples=%d, least trace union=%d, threshold=%d" %
              (t, comb(len(traces), 4), least, r))
    for t in range(1, 100001):
        r = (16 * t + 2) // 3
        assert r == 5 * t + 1 + (t - 1) // 3
        assert 2 * t + 1 + 5 * (r - 2 * t - 1) >= 3 * r - 2
    print("threshold arithmetic through t=100000: OK")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    arcs()
    two_copy(60)
    transition(60)
    cycle()
    cap_loss()
    capacities()
    sharpness()
    print("PASS")
