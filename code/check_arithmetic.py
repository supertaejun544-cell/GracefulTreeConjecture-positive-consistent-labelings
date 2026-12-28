"""Supplement to 'Positive consistent labelings of rooted trees with span at most 2^17 n'.

Run: python check_arithmetic.py
Standard Python 3, no dependencies. This checks local affine identities,
endpoint inequalities, the opening tables and the worked example. The paper
proves the global construction, divisibility, independence and counting claims.
The proof does not depend on this program.
"""
from fractions import Fraction as Q
from itertools import product


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def odd(x):
    require(isinstance(x, int) and x > 0, "positive integer")
    return x // (x & -x)


def steps(p, values):
    return [b - a for a, b in zip([p] + values, values)]


def join(p, c, y):
    return [p-y, p-y-c, y-c, 2*y-p, y, c]


def close(form, p, H, theta, u):
    if form == 1:
        z = [p+u, p+u+theta, 2*p+3*u+theta, p+2*u, u, 2*p+4*u+theta]
    else:
        z = [u, u+theta, 2*u+theta, p-u, p-3*u-theta, p-2*u]
    return z + [H, H-z[5]]


def basis(d):
    # Equality on zero and the coordinate vectors suffices for affine maps.
    yield [0]*d
    for i in range(d):
        yield [int(i == j) for j in range(d)]


def identities():
    for p, c, y in basis(3):
        b1, b2, b3, b4, b5, b6 = z = join(p, c, y)
        require(steps(p, z) == [-b5, -c, b4, -b2, b1, -b3], "join")
        require(b6 == c, "join endpoint")
    for p, H, theta, u in basis(4):
        for form in (1, 2):
            a1, a2, a3, a4, a5, a6, _, w = z = close(form, p, H, theta, u)
            start = ([a5, theta, a4, -a2, -a1, a3] if form == 1 else
                     [-a4, theta, a1, a5, -a3, a2])
            require(steps(p, z) == start + [w, -a6], "closure increments")
    print("All signed step identities hold on affine bases.")


def windows():
    # Units of F. Each endpoint at one stage is affine in the earlier
    # variables. Nested linear interpolation therefore checks weak extrema.
    for p, c, d in product((56, 1024), (0, 10), (5, 10)):
        z = join(p, c, Q(p, 2)+d)
        require(min(z[:5]) >= 8 and max(z[:5]) <= p, "join window")
        k = join(p, c, Q(p, 2)+5)
        l = join(p, c, Q(p, 2)+10)
        for a, b in zip(k[:5], l[:5]):
            require(max(a,b) <= 2*min(a,b), "join range")
    print("Join endpoint inequalities passed.")
    attained = [set() for _ in range(5)]
    for t in (0, 113):
        for H in (833+t, 1024):
            # (formula, sign, p lower, p upper, u lower)
            cases = [(1, 1, 0, 2*t, 56), (1, -1, 2*t, 245+t, 56),
                     (2, 1, 245+t, 700, 56), (2, -1, 700, H, 170),
                     (2, 1, H, 1024, 170)]
            for i, (form, sign, lo, hi, base) in enumerate(cases):
                require(lo <= hi, "ordered endpoints")
                for p in (lo, hi):
                    ends = []
                    for u in (base, base+7):
                        z = close(form, p, H, sign*t, u)
                        require(min(z) >= 56 and max(z) <= 1024, "closure range")
                        if form == 1:
                            require(max(z[:6]) <= z[5] <= 742+t, "first formula")
                            require(z[-1] >= 91, "first complement")
                        else:
                            require(max(z[:6]) <= p, "second formula")
                            if i == 2:
                                require(H-p >= 2*t+20, "second separation")
                            else:
                                require(z[-1] >= 149, "large complement")
                        ends.append(z[:6] + z[-1:])
                    for x, y in zip(*ends):
                        require(0 < abs(x-y) <= (28 if form == 1 else 21),
                                "nonconstant affine width")
                        require(max(x,y) <= 2*min(x,y), "closure range ratio")
                    attained[i].add(min(min(w) for w in ends))
    print("Closure endpoint inequalities passed. Minimum over each closed region:",
          [min(v) for v in attained])


def opening_and_example():
    for q, x, pairs in [(1, [1024,56,113,57], [(968,113)]),
                        (2, [1024,57,967,56], [(910,57),(911,56)])]:
        lengths = list(map(abs, steps(0, x)))
        head, tail = zip(*pairs)
        require(sorted(x+list(head)) == sorted(lengths+list(tail)), "opening")
        require(len({odd(v) for v in x+list(head)}) == 4+q, "opening odd parts")
        require(min(head)-20 >= 890 and max(tail) <= 113, "headroom")
        require(min(head)-20-max(10,max(tail)) >= 833, "paired margin")
    print("Both openings passed.")

    # Example 6.3. All exponents of two are evaluated as integers.
    n, B = 32, 128
    F = n*B
    k = F//2
    require(k == 2048 and k % B == 0, "unit")
    opened = [2048,112,226,114]
    H, t, c, v = 1936, 226, 17, 18
    require(16 < c < 20 and 16 < v < 20, "split window")
    require(67 < 70 < 77, "join window")
    split = join(opened[-1], c, 70) + [H, v]
    require(112 < 116 < 126 and 340 < 344 < 354, "closure windows")
    first = close(1, split[-1], H-v, v, 116)
    require(first[-1]*k == 700*F and first[-1] < H-c, "boundary")
    second = close(2, first[-1], H-c, -t, 344)
    seeds = opened + split + first + second
    require(seeds == [2048,112,226,114, 44,27,53,26,70,17,1936,18,
                      134,152,402,250,116,518,1918,1400,
                      344,118,462,1056,594,712,1919,1207], "label table")
    parts = list(map(odd, seeds))
    require(parts == [1,7,113,57, 11,27,53,13,35,17,121,9,
                      67,19,201,125,29,259,959,175,
                      43,59,231,33,297,89,1919,1207], "odd part table")
    require(len(set(parts)) == 28, "freshness")
    x = [z*k for z in seeds]
    x += [1207*(2**j) for j in (10,9,8)]
    require(len(x) == len(set(x)) == n-1 and min(x) > 0, "injectivity")
    require(sorted(x) == sorted(map(abs, steps(0,x))), "example lengths")
    require(max(x) == 1024*F == 2**17*n == 131072*n, "example span")
    print("Example 6.3 passed for all 31 edges, including the last three halves.")


if __name__ == "__main__":
    identities()
    windows()
    opening_and_example()
