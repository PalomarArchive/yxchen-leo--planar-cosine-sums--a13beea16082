# The optimal infimum of a planar cosine sum

**Chen Yanxi** · Manuscript dated 16 December 2026 · 8 pages

[Read the paper](output/pdf/PlanarCosineSums.pdf) · [TeX](paper/main.tex) · [Theorem map](docs/theorem-map.md) · [Lean proofs](lean/Solution.lean) · [Verification record](verification/README.md)

Among sums of $N\ge3$ cosines on the plane with distinct unit directions modulo sign and real coefficients whose squares sum to one,

$$
\max_{a,\theta,\phi}\inf_{z\in\mathbb R^2}\sum_i a_i\cos(u_i\cdot z+\phi_i)=-\frac{\sqrt{3}}2.
$$

A hexagonal triple with equal coefficients attains the value. Further directions may have coefficient zero. A nonnegative shift satisfies the sharp second-moment bound with factor $5/3$.

[Original question, MO209236](https://mathoverflow.net/questions/209236) · [Proof outline](docs/proof-outline.md) · [History](HISTORY.md)

## Formal proof and scope

Theorem 1.1, Remark 1.2 and Corollary 1.3. This includes realization for every N at least three, a nonattained infimum and convergence of spatial averages over expanding squares.

We use the infimum because even finite sums can fail to attain it. The maximizing triple does attain it. Signed amplitudes and phases in [0, π) allow arbitrary phases. Extra coefficients may be zero. Uniqueness of the extremizer is outside the claim.

The [Lean guide](lean/README.md) explains the separation between the [independent statements](lean/Challenge.lean) and their solutions. The [machine-readable map](formalization.yaml) records 4 main targets and 22 additional audited declarations. The proof modules contain no placeholders.

The rational computation verifies the scalar comparisons, including Bernstein coefficients on 64 subintervals and a short lattice-vector enumeration. Lean proves the inequalities without consuming this Python output.

The hexagonal example and several small or special cases predate the general proof. Earlier moment and lattice observations are credited below. We make no assertion that all extremizers are hexagonal.

## Reproduce the results

With Git, Python 3.10 or later, elan and either Tectonic or XeLaTeX, run the following from the repository root.

```sh
cd lean
lake exe cache get
cd ..
python scripts/verify_all.py
```

To run just the exact computations, use `python scripts/check_computations.py`. For individual checks, an offline Mathlib checkout or the source package, see the [reproduction guide](docs/reproducibility.md). A PDF build leaves the checked-in manuscript unchanged.

## Attribution and citation

This manuscript and its accompanying formalization used OpenAI Codex (GPT-6) extensively. [Contributions and sources](docs/contributions.md) describes the roles of earlier contributors, the source history and AI assistance. This repository makes no claim of priority or peer review.

For the paper use the [BibTeX entry](citation.bib). The [citation file](CITATION.cff) also identifies the software version. [History](HISTORY.md) records the changes in this edition.

## Rights

The software, including the Lean code, computations, verification scripts and workflow, is distributed under the [Apache License, Version 2.0](LICENSE). The manuscript, its TeX sources and the PDF are © 2026 Chen Yanxi. **All rights reserved for the manuscript.** See [NOTICE](NOTICE) for the boundary and the upstream notices.
