# Constructing a labeling

[Back to the result](../README.md) · [Manuscript](../paper/positive-consistent-labelings.pdf)

The reference implementation uses Python's standard library. It was tested with Python 3.12. There is no installation step.

## Try a tree

Start Python in the `code/` directory and run this example.

```python
from construct import label_tree

# A path on 32 vertices, with the first endpoint as root.
parent = [-1] + list(range(31))
labels = label_tree(parent)

lengths = [abs(labels[v] - labels[parent[v]]) for v in range(1, len(parent))]
print(len(labels), labels[0], max(labels))
print(sorted(labels[1:]) == sorted(lengths))
```

Expected output

```text
32 0 4194304
True
```

This path has 31 edges. Its maximum label is $2^{17} \cdot 32$. The choices in Example 6.3 of the paper are made by hand. The code scans admissible values in increasing order, so the individual labels can differ.

## Specify the root and edges

Use a list of length $n$. Vertex indices run from 0 to $n-1$. Number your desired root 0 and give it the sentinel parent `-1`. For each other vertex `v`, set `parent[v]` to the index of its neighbor on the way to the root. A parent can have a larger index than its child.

For example, `[-1, 3, 0, 0]` represents edges 0–2, 0–3 and 3–1. The one-vertex tree is `[-1]`.

[`label_tree(parent)`](construct.py) returns a list indexed by the same vertices. It verifies that the labels are distinct nonnegative integers, the root has label zero, the span meets the bound, and the positive labels match the multiset of edge lengths. An invalid parent index or a component disconnected from the root raises `ValueError`.

## Reproduce the checks

Run the commands below from the **repository root**.

| Command | What it checks |
| --- | --- |
| `python code/construct.py` | Prints the spans of path and star examples. |
| `python code/check_arithmetic.py` | Tests the signed edge increments on affine bases, endpoint inequalities, both openings, and all 31 edges of Example 6.3. |
| `python code/test_construction.py` | Builds labelings and independently compares label and length multiplicities using the original parent arrays. |

The [construction tests](test_construction.py) cover 5,914 small parent arrays, 199 paths, 199 stars, 900 trees with permuted indices, 91 branching examples, and four combs. These are 7,307 test inputs. Different inputs can represent the same tree shape. The randomized cases use the fixed seed `131072`. Six additional inputs check error handling.

The [arithmetic checks](check_arithmetic.py) use integer and rational arithmetic. Endpoint tests check weak inequalities on closed intervals. The manuscript proves the strict inequalities for the open intervals and the existence of simultaneous collision-free choices.
