"""Construct a positive consistent labeling of a rooted tree.

Use label_tree(parent) with vertices 0,...,n-1, root 0, parent[0] = -1.
For x > 0, parent[x] is the parent of x. Arbitrary vertex order is allowed.
All arithmetic is exact. Only the standard library is needed.
"""

from collections import deque
from fractions import Fraction
from math import ceil


def verify(parent, f):
    """Check the final labeling directly on the given parent edges."""
    n = len(parent)
    if (len(f) != n or f[0] != 0 or len(set(f)) != n
            or any(type(a) is not int or a < 0 for a in f)
            or max(f) > 131072*n):
        raise ArithmeticError("Label domain, root, injectivity or span failed")
    lengths = sorted(abs(f[v] - f[parent[v]]) for v in range(1, n))
    if sorted(f[1:]) != lengths:
        raise ArithmeticError("Positive labels and lengths differ")


def label_tree(parent):
    n = len(parent)
    if not n or parent[0] != -1:
        raise ValueError("Use root 0 and parent[0] = -1")
    children = [[] for _ in parent]
    for v in range(1, n):
        x = parent[v]
        if type(x) is not int or not 0 <= x < n:
            raise ValueError("Invalid parent index")
        children[x].append(v)
    order = [0]
    for x in order:  # Entries appended here are visited in breadth-first order.
        order.extend(children[x])
    if len(order) != n:
        raise ValueError("The parent array is not a tree rooted at 0")
    height, size = [0]*n, [1]*n
    for v in reversed(order[1:]):
        x = parent[v]
        size[x] += size[v]
        height[x] = max(height[x], 1+height[v])

    f = [None]*n
    f[0] = 0
    reserved = set()

    def reserve(values):
        """Add all odd parts at once or leave the set unchanged."""
        if min(values) <= 0:
            raise ArithmeticError("Nonpositive value")
        parts = {x // (x & -x) for x in values}
        if len(parts) != len(values) or not reserved.isdisjoint(parts):
            return False
        reserved.update(parts)
        return True

    def choose(lo, hi, step, forms, offset=0):
        """Scan an open interval on the grid offset + step*Z (Lemma 2.2)."""
        first = (lo-offset)//step + 1
        stop = ceil(Fraction(hi-offset)/step)
        for i in range(first, stop):
            z = offset + step*i
            if reserve(forms(z)):
                return z
        raise ArithmeticError("Exhausted interval")

    h = 10 if height[0] <= 11 else 7
    B = 2**h
    F = B*n
    marked = {0, *children[0]}

    def fill(x, M):
        """Fill all unmarked child subtrees of a marked vertex (Lemma 2.3)."""
        pending = deque([(x, 1)])
        while pending:
            v, j = pending.popleft()
            ch = [w for w in children[v] if w not in marked]
            if not ch:
                continue
            p, unit = f[v], B >> j
            if j > h or p % (2*unit) or p < (h+2-j)*2*unit*M:
                raise ArithmeticError("Short subtree hypothesis")
            if len(ch) % 2:
                f[ch[0]] = p//2
            for i in range(len(ch) % 2, len(ch), 2):
                if j == h:
                    y = choose(0, p, 2, lambda z: (z, p-z), 1)
                else:
                    d = unit*M
                    y = choose(p//2-d, p//2+d, unit, lambda z: (z, p-z))
                f[ch[i]], f[ch[i+1]] = y, p-y
            pending.extend((w, j+1) for w in ch)

    if height[0] <= 11:  # Proposition 2.4
        for i, v in enumerate(children[0], 1):
            f[v] = 11*F + i*B
        if children[0] and not reserve([f[v] for v in children[0]]):
            raise ArithmeticError("Initial children")
        for v in children[0]:
            fill(v, n)
        verify(parent, f)
        return f

    def descend(v, k):
        path = [v]
        for _ in range(k-1):
            path.append(max(children[path[-1]], key=height.__getitem__))
        return path

    # Lemma 3.1. The input of each path is the parent of its first vertex.
    opening = descend(max(children[0], key=height.__getitem__), 4)
    marked.update(opening)
    inputs = opening + [x for x in children[0] if x != opening[0]]
    paths, colors, owner = [], [[], []], {}
    for x in inputs:
        for v in children[x]:
            if v in marked or height[v] < 7:
                continue
            path = descend(v, 8)
            color = 1-owner[x] if x in owner else 0
            colors[color].append(len(paths))
            paths.append(path)
            marked.update(path)
            inputs.extend(path)
            owner.update((w, color) for w in path)
    P = len(paths)
    q = 1 if P % 2 else 2
    D = (P-q)//2
    splits = set(max(colors, key=len)[:D])

    if q == 1:
        start, initial = (1024, 56, 113, 57), [(968, 113)]
    else:
        start, initial = (1024, 57, 967, 56), [(910, 57), (911, 56)]
    for v, a in zip(opening, start):
        f[v] = a*F
    pairs = deque((H*F, t*F) for H, t in initial)
    if not reserve([f[v] for v in opening]+[H for H, t in pairs]):
        raise ArithmeticError("Opening")

    def weight(j):
        return sum(size[w] for x in paths[j][5:]
                   for w in children[x] if w not in marked)

    # Proposition 4.1. No division by D when there are no splits.
    for i, j in enumerate(sorted(splits, key=lambda j: (weight(j), j)), 1):
        M = Fraction(n*i, D)
        Fi = B*M
        H, t = pairs.popleft()
        c = choose(8*Fi, 10*Fi, B, lambda z: (z, H-z))
        v = choose(8*Fi, 10*Fi, B, lambda z: (z, H-z))
        pairs.extend(((H-c, t), (H-v, v)))
        for x, a in zip(paths[j][5:], (c, H, v)):
            f[x] = a
            fill(x, M)

    # Match in reverse queue order. No compatibility condition is needed.
    closures = [j for j in range(P) if j not in splits]
    if len(closures) != len(pairs):
        raise ArithmeticError("Pair count")
    match = dict(zip(closures, reversed(pairs)))
    for x in children[0]:
        if x != opening[0]:
            f[x] = choose(56*F, 57*F, B, lambda y: (y,))

    # Lemmas 5.1 and 5.2, used in the selection order of Proposition 6.2.
    for j, path in enumerate(paths):
        p = f[parent[path[0]]]
        if j in splits:
            c = f[path[5]]

            def join(y):
                return (p-y, p-y-c, y-c, 2*y-p, y)

            Y = choose(p//2+5*F, p//2+10*F, B, join)
            for x, a in zip(path[:5], join(Y)):
                f[x] = a
        else:
            H, t = match[j]
            if p <= 245*F+t:
                theta = t if p <= 2*t else -t
                base = 56

                def forms(u):
                    z = 2*p+4*u+theta
                    return (p+u, p+u+theta, z-u, p+2*u, u, z, H-z)
            else:
                theta = t if p < 700*F or p > H else -t
                base = 56 if p < 700*F else 170

                def forms(u):
                    return (u, u+theta, 2*u+theta, p-u, p-3*u-theta,
                            p-2*u, H-p+2*u)

            u = choose(base*F, (base+7)*F, B, forms)
            a = forms(u)
            for x, y in zip(path, a[:6] + (H, a[6])):
                f[x] = y
    done = {x for j in splits for x in paths[j][5:]}
    for x in inputs:
        if x not in done:
            fill(x, n)
    verify(parent, f)
    return f


if __name__ == "__main__":
    for n in (1, 2, 12, 13, 21, 29, 32, 37, 53, 200):
        for name, parent in (("path", [-1] + list(range(n-1))),
                             ("star", [-1] + [0]*(n-1))):
            labels = label_tree(parent)
            print(f"{name:4}  n={n:3}  span={max(labels)}  verified")
