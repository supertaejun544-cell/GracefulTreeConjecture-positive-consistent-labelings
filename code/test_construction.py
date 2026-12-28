"""Reproducible tests for construct.py. Run with Python 3 in this directory."""

from collections import Counter
from itertools import product
from random import Random

from construct import label_tree


def check(parent):
    f = label_tree(parent)
    n = len(parent)
    if not (len(f) == len(set(f)) == n and f[0] == min(f) == 0
            and all(type(v) is int for v in f) and max(f) <= 131072*n):
        raise ArithmeticError("Domain, injectivity or span failed")
    edges = Counter(abs(f[i]-f[v]) for i, v in enumerate(parent) if i)
    if Counter(f[1:]) != edges:
        raise ArithmeticError("Multiplicities differ")


def cases():
    # Every increasing parent array of orders 1 to 8, with repetitions of shapes.
    for n in range(1, 9):
        for parents in product(*(range(j) for j in range(1, n))):
            yield "small", [-1] + list(parents)
    for n in range(1, 200):
        yield "path", [-1] + list(range(n-1))
        yield "star", [-1] + [0]*(n-1)

    # Random trees with a distinguished initial path. Permute all nonroot indices.
    rng = Random(131072)
    for _ in range(900):
        n = rng.randrange(15, 400)
        length = rng.randrange(1, n)
        parent = [-1] + list(range(length-1))
        for j in range(length, n):
            parent.append(rng.randrange(max(0, j-rng.randrange(2, n)), j))
        perm = list(range(1, n))
        rng.shuffle(perm)
        perm = [0] + perm
        values = [-1]*n
        for i in range(1, n):
            values[perm[i]] = perm[parent[i]]
        yield "permuted", values

    # Long arms with many leaf groups.
    for arms in range(1, 14):
        for length in (8, 12, 19, 20, 23, 28, 50):
            parent = [-1]
            for _ in range(arms):
                v = 0
                for j in range(length):
                    parent.append(v)
                    v = len(parent)-1
                    if j % 8 == 3:
                        parent.extend([v]*17)
            yield "branches", parent

    # Seven levels alternating between two and three children at a time.
    for n in (17, 55, 103, 408):
        parent = [-1] + list(range(n-1))
        for j in range(2, n, 3):
            x = j
            for k in range(7):
                parent.extend([x]*(2+(k % 2)))
                x = len(parent)-1
        yield "comb", parent


if __name__ == "__main__":
    counts = Counter()
    for name, parent in cases():
        check(parent)
        counts[name] += 1
    print(sum(counts.values()), "cases passed", dict(counts))
    for bad in ([], [0], [-1, 1], [-1, -1], [-1, 2, 1], [-1, 4]):
        try:
            label_tree(bad)
        except ValueError:
            continue
        raise ArithmeticError("Invalid input was accepted")
    print("Invalid input tests passed.")
