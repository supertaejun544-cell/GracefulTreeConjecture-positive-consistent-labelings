# Positive consistent labelings of rooted trees

**[Read the paper](paper/positive-consistent-labelings.pdf)** · [One-page proof guide](paper/proof-guide.pdf) · [Python implementation](code/) · [LaTeX source](paper/positive-consistent-labelings.tex)

Pick any vertex of a tree and give it the label zero. Can you assign distinct positive integers to the other vertices so that **every positive label occurs exactly once as an edge length**? The length of an edge is the absolute difference between its endpoint labels.

Such a labeling is called **positive consistent**. Its largest label is its *span*. How small can the span be when the root is fixed?

## The result

**Theorem 1.2.** For every tree $T$ on $n$ vertices and every prescribed root $\rho$, the minimum possible span $\sigma(T,\rho)$ satisfies

$$
\boxed{\sigma(T,\rho) \le 2^{17}n = 131{,}072n}
$$

**Our construction reduces the linear coefficient by a factor of $2^{295}$.** For the same tree and prescribed root, [Younso's Appendix K, Theorem 11](https://hexagonmath.org/pdf/2612.01789v4#page=61) gives $2^{312}n$. Dividing that bound by ours gives $2^{312-17} \approx 6.37 \times 10^{88}$.

**This does not prove the Graceful Tree Conjecture.** The bound holds for every prescribed root and allows gaps between labels. The conjecture requires [a labeling with no gaps for at least one choice of root](#what-would-prove-the-graceful-tree-conjecture).

## Timeline of the prescribed-root problem

These selected milestones concern positive consistent labelings with a prescribed root. Throughout, $n$ counts vertices, so a tree has $n-1$ edges. Dates for preprints refer to the linked versions.

| Date | Work | Result for the prescribed root |
| --- | --- | --- |
| 1986 | [Peter J. Slater](https://www.sciencedirect.com/science/article/pii/0012365X86901007), [finite-tree lemma restated as Theorem 3](https://jims-a.org/index.php/jimsa/article/download/25/pdf_1/373#page=2) | Existence for every rooted tree, so $\sigma(T,\rho)$ is finite. |
| [2012](https://jims-a.org/index.php/jimsa/article/view/25) | [Slater, Problem 2c](https://jims-a.org/index.php/jimsa/article/download/25/pdf_1/373#page=3) | Asked how large the minimum span can be over all trees and roots of a given order. |
| 2014 | [Matthew C. Superdock, Theorem 5.9 and Corollary 5.10](https://arxiv.org/pdf/1403.1564#page=83) | Constructed consistent labelings and showed that sufficiently many leaves at the chosen vertex guarantee gracefulness. |
| Nov 2026 | [Akram Younso, §2.2](https://hexagonmath.org/pdf/2611.01141v1#page=4) | A rooted labeling with span at most $4096n^6(9+3\lceil\log_2 n\rceil)$. |
| 13 Dec 2026 | [Younso, Appendix K, Theorem 11](https://hexagonmath.org/pdf/2612.01789v4#page=61) | Linear bound $2^{312}n$. |
| 14 Dec 2026 | [Yusong Wu, Lemma 2.2](https://aixiv.online/pdf/2612.04431v1#page=3) and [its application](https://aixiv.online/pdf/2612.04431v1#page=5) | A quadratic construction giving $2^{23}n^2+12n+4$. |
| 15 Dec 2026 | [Bowen Liu, Theorem 1.4](https://arxiv.org/pdf/2612.24069v1#page=4) | A different linear construction giving $10^{106}(n-1)$. |
| **28 Dec 2026** | **[This manuscript, Theorem 1.2](paper/positive-consistent-labelings.pdf)** | **$2^{17}n = 131{,}072n$** for every prescribed root. |

Two entries specialize intermediate constructions from papers on leaf extensions. In November, Younso's [bound on the starting labels](https://hexagonmath.org/pdf/2611.01141v1#page=2) has $S=n$ when all new leaves go to the root. For Wu's construction, set the ambient order $H=n$ and apply Lemma 2.2 to the child subtrees of the root. Both estimates concern the original tree before any leaves are added.

Among the two earlier linear bounds in the table, Younso's is smaller for every $n\ge 2$. Liu counts edges, so the ratio of his upper bound to ours is

$$
\frac{10^{106}(n-1)}{2^{17}n} \ge \frac{10^{106}}{2^{18}} > 3.81 \times 10^{100}.
$$

These comparisons measure the improvement in the **guaranteed upper bound**. The minimum span of any particular tree can be much smaller.

## Why gaps are useful

Read the solid path below from the root to the right. Its vertex labels are **0, 7, 3, 4, 1**. The edge lengths are **7, 4, 1, 3**. The same four positive numbers occur on both lists.

![A path labeled 0, 7, 3, 4, 1 has edge lengths 7, 4, 1, 3. Dashed edges to three new leaves at zero supply the missing lengths 2, 5 and 6.](paper/leaf-extension.svg)

The missing numbers are **2, 5, and 6**. Attach three leaves to the root and give them those labels. Each new edge has exactly the length written on its leaf. The enlarged tree now uses every label from 0 to 7 and every length from 1 to 7 exactly once. It is graceful.

**Corollary 6.4** gives the general rule. Attach $N-(n-1)$ new leaves at the chosen root to reach $N$ edges in total. For every integer $N \ge 2^{17}n$, the enlarged tree admits a graceful labeling with that root at zero.

## What would prove the Graceful Tree Conjecture?

**The exact target is span $n-1$ for some root of every $n$-vertex tree.** In our notation, the conjecture is equivalent to

$$
\min_{\rho \in V(T)} \sigma(T,\rho) = n-1.
$$

There are $n$ distinct nonnegative labels, so the span is at least $n-1$. At equality the labels must be $0,1,\ldots,n-1$. Positive consistency then gives each edge length from $1$ through $n-1$ exactly once. Conversely, a graceful labeling attains equality at its vertex labeled zero.

**A bound of $n$ would also suffice after deleting one leaf.** The single-vertex tree is graceful with label zero. For every tree $T$ on $n+1$ vertices with $n\ge 1$, it would be enough to find one leaf $z$ with neighbor $v$ such that

$$
\sigma(T-z,v) \le n.
$$

The remaining $n$ vertices would use all but one integer in $0,\ldots,n$. Since $v$ has label zero, the missing integer is positive. It is also the only missing edge length. Giving it to $z$ completes a graceful labeling of the original tree.

A uniform bound of $\sigma(H,v)\le n$ for every rooted $n$-vertex tree $H$ would therefore suffice. The leaf argument needs only one suitable choice of $z$ per tree. Our bound of $131{,}072n$ still permits many gaps, while restoring one leaf fills just one.

## How the proof works

Short branches can be filled by pairing children and occasionally halving a parent label. Repeated halving on a long path would require a starting label divisible by a large power of two. For trees of height at least twelve, the construction selects paths of eight edges, leaving only branches of height at most seven.

During construction, a label may still be missing from the list of edge lengths, while a length may be missing from the list of labels. Following [Younso's Appendix K](https://hexagonmath.org/pdf/2612.01789v4#page=61), the proof keeps these two values together as a *pending pair*.

Younso's construction selects paths of 28 edges and can leave branches of height 83. We give each selected path a single job, either splitting one pair into two or settling any one pending pair. Both operations fit in eight edges. Reducing the remaining height from 83 to seven limits the number of successive halvings and helps explain the smaller coefficient. The [proof guide](paper/proof-guide.pdf) traces the estimates.

| Where to start | In the manuscript |
| --- | --- |
| Definition and main theorem | Page 1 |
| Avoiding collisions and handling short trees | Pages 2–4 |
| Selecting paths and splitting pairs | Pages 4–7 |
| Completing paths and deriving the bound | Pages 8–11 |
| Worked 31-edge example and leaf extensions | Pages 11–12 |

## Run the checks

From the repository root, run the two scripts with Python 3.12. Both use only the standard library.

```sh
python code/check_arithmetic.py
python code/test_construction.py
```

The first checks the path formulas, numerical endpoints, and worked example. The second checks **7,307 input cases** directly against their original edges, plus six invalid inputs. The general proof is in the manuscript and does not rely on these computations.

See [the code guide](code/README.md) to label your own tree or [the paper guide](paper/README.md) to rebuild the PDF.

## Citation and contributions

**GPT-6.3 Astra prompted by Taejun Choi** (2026). *Positive consistent labelings of rooted trees with span at most $2^{17}n$*. Research manuscript. [Citation metadata](CITATION.cff)

Taejun Choi chose the mathematical direction and set the research objective. GPT-6.3 Astra carried out a substantial part of the mathematical research, developed the construction and proof, and wrote the manuscript. Other AI assistants helped check the arguments.

The manuscript has not undergone external peer review or formal proof verification.

## License

Copyright (c) 2026 Taejun Choi. Distributed under the [MIT License](LICENSE).
