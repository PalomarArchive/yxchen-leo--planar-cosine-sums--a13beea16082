# The optimal infimum of a planar cosine sum

**Chen Yanxi · MO209236 · Lean 4.35.0 · v1.1.0**

[Paper](https://github.com/yxchen-leo/planar-cosine-sums/blob/2be49692e72097e6c37bfe41bc7c2011e9312cba/output/pdf/PlanarCosineSums.pdf) · [Source release](https://github.com/yxchen-leo/planar-cosine-sums/tree/2be49692e72097e6c37bfe41bc7c2011e9312cba) · [Independent statements](lean/Challenge.lean) · [Proofs](lean/Solution.lean) · [Statement map](formalization.yaml)

Write $U(z)$ for a real cosine sum with distinct unit directions modulo sign and amplitudes whose squares sum to one. For the hexagonal triple $U_*$ with equal amplitudes and zero phases, every such $U$ admits a point $z$ satisfying

$$
U(z) \le \min_w U_*(w) = -\frac{\sqrt{3}}{2}.
$$

If the infimum of $U$ equals this bound, the same point attains it. Other sums can fail to have a minimum. This distinction matters for [Daniel Soudry's question](https://mathoverflow.net/questions/209236).

## Ten statements in the Comparator check

The first four statements are retained from the [earlier Lean snapshot](https://github.com/yxchen-leo/planar-cosine-sums/tree/69e97c2d6df7f084e4449ff7a881620c62fac43c). The six additions give a pointwise witness, attainment, direct comparison with the hexagon, two extremal formulations and the Fourier corollary. Each link opens the proof in the `PlanarCosineSumsClaim` namespace.

| Declaration | Mathematical content |
| --- | --- |
| [`optimum`](lean/Solution.lean#L33) | For every $N \ge 3$, the largest infimum of the normalized sums is $-\sqrt{3}/2$. |
| [`hexagon`](lean/Solution.lean#L36) | The equal-weight hexagonal triple has an attained minimum of $-\sqrt{3}/2$. |
| [`second_moment`](lean/Solution.lean#L39) | For $r\ge0$ and $b+rU\ge0$, the spatial means of $b+rU$ and its square converge to $b$ and $b^2+r^2/2$. The second limit is at most $5b^2/3$. |
| [`no_minimum`](lean/Solution.lean#L47) | There is an admissible three-term sum with infimum $-\sqrt{3}$ that never attains it. |
| [`pointwise`](lean/Solution.lean#L57) | Every admissible wave has at least one point with value at most $-\sqrt{3}/2$. |
| [`attainment`](lean/Solution.lean#L62) | Every wave with infimum $-\sqrt{3}/2$ attains this value. |
| [`comparison`](lean/Solution.lean#L68) | For each $N \ge 3$ the hexagonal triple can be realized, and each competitor has one point where it is no larger than the hexagon at any point. |
| [`max_of_minima`](lean/Solution.lean#L78) | Among waves attaining their minima, the maximum of these minima is $-\sqrt{3}/2$. |
| [`max_guarantee`](lean/Solution.lean#L84) | The largest lower bound achievable everywhere by any one admissible wave is $-\sqrt{3}/2$. |
| [`fourier_share`](lean/Solution.lean#L90) | For nonnegative $b+rU$ of unit mean square, one Fourier coefficient from each opposite pair contributes a total squared modulus of at most $1/5$. For $N\ge 3$ the bound is attained. |

The fixed-size extremal statements take angles and phases in $[0,\pi)$ and allow zero coefficients. The pointwise and attainment lemmas allow arbitrary real phases. Spatial averages use squares $[-T,T]^2$ as $T$ tends to infinity. The argument does not assert uniqueness of the hexagon.

## Reproducing the check

Run these commands from the repository root.

```sh
cd lean
lake exe cache get
lake build Solution
lake build Challenge
```

The [Comparator configuration](lean/comparator.json) selects all ten results. Only the independent challenge has proof placeholders. The solution imports the proof modules separately. The permitted axioms are `propext`, `Classical.choice` and `Quot.sound`.

The [module guide](lean/README.md) gives the import order. The [full release](https://github.com/yxchen-leo/planar-cosine-sums/tree/2be49692e72097e6c37bfe41bc7c2011e9312cba) includes the article, computations and scripts to compare the statements, audit 50 declarations and replay the exported proof. See the [verification record](https://github.com/yxchen-leo/planar-cosine-sums/blob/2be49692e72097e6c37bfe41bc7c2011e9312cba/verification/README.md).

## Sources and attribution

Daniel Soudry proposed the problem and the hexagonal example. strickvl contributed the statement, results through five directions and a lattice observation. brennanmceachran suggested the moment strategy in note 2499054. Earlier contributions include SirMacke and the separate finite averaging work of alan008.

The [earlier proof](https://github.com/lefttosolve2/open-math-agents/pull/292928) established the infimum bound and the hexagonal minimum. The [contribution history](https://github.com/yxchen-leo/planar-cosine-sums/blob/2be49692e72097e6c37bfe41bc7c2011e9312cba/docs/contributions.md) describes the pointwise extension and lists earlier work. OpenAI Codex (GPT-6) assisted extensively with the research, proof development, formalization, computation, verification and writing. Chen Yanxi is the author and responsible maintainer. No independent peer review or priority determination is claimed.

This Lean snapshot is distributed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) and the [upstream notice](lean/UPSTREAM-NOTICE.txt). The separately linked manuscript is outside the software license.
