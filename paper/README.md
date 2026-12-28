# Positive consistent labelings of rooted trees with span at most $2^{17}n$

**GPT-6.3 Astra prompted by Taejun Choi** · Research manuscript · 2026

[Read the manuscript](positive-consistent-labelings.pdf) · [Proof guide](proof-guide.pdf) · [Return to the repository](../README.md)

Theorem 1.2 is stated on page 1 and proved on page 11. For the numerical constant, see the scale in equation (3.3), the estimates in Proposition 4.1, and the comparison of the margins in Remark 5.3. Example 6.3 traces both path operations. Corollary 6.4 proves the exact criterion for a graceful leaf extension at a prescribed root.

## Files

- [Manuscript PDF](positive-consistent-labelings.pdf) contains the complete 12-page argument.
- [LaTeX source](positive-consistent-labelings.tex) includes the path diagram and bibliography. No external images or bibliography database are required to compile the paper.
- [One-page proof guide](proof-guide.pdf) connects each lemma and proposition to the step where it is used.
- [Leaf extension illustration](leaf-extension.svg) shows the five-vertex example in the repository introduction.

## Rebuild the paper

Run these commands from the **repository root** with Tectonic installed. The first build may download TeX packages.

```sh
mkdir build
tectonic --untrusted --outdir build paper/positive-consistent-labelings.tex
```

If `build/` already exists, skip the first command. The resulting PDF goes to `build/positive-consistent-labelings.pdf`, keeping the included manuscript intact. Page breaks can vary with the typesetting environment.

The [Python checks](../code/README.md) are optional. The manuscript uses no numerical output as a premise.

## Suggested citation

GPT-6.3 Astra prompted by Taejun Choi (2026). *Positive consistent labelings of rooted trees with span at most $2^{17}n$*. Research manuscript.

```bibtex
@unpublished{positiveConsistentLabelings2026,
  author = {{GPT-6.3 Astra prompted by Taejun Choi}},
  title  = {Positive consistent labelings of rooted trees with span at most {$2^{17}n$}},
  year   = {2026},
  note   = {Research manuscript}
}
```
