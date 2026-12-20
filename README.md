# The optimal infimum of a planar cosine sum

**Chen Yanxi · MO209236 · Lean 4.35.0 · Repository v1.1.1**

[Paper](https://github.com/yxchen-leo/planar-cosine-sums/blob/4a5c1ca37f8cc30c78ec4d9b4cbe6bc480e0ec0b/output/pdf/PlanarCosineSums.pdf) · [Source release](https://github.com/yxchen-leo/planar-cosine-sums/tree/4a5c1ca37f8cc30c78ec4d9b4cbe6bc480e0ec0b) · [Independent statements](lean/Challenge.lean) · [Proofs](lean/Solution.lean) · [Statement map](formalization.yaml)

Let $U(z)$ be a real cosine sum with $N\ge 3$ distinct unit directions modulo sign and amplitudes whose squares sum to one. Let $U_*$ have angles $0,\pi/3,2\pi/3$, zero phases and three amplitudes $1/\sqrt{3}$. For larger $N$, pad this triple with zero amplitudes. Every such $U$ admits a point $z$ satisfying

$$
U(z) \le \min_w U_*(w) = -\frac{\sqrt{3}}{2}.
$$

If the infimum of $U$ equals this bound, the same point attains it. Other sums can fail to have a minimum. This distinction matters for [Daniel Soudry's question](https://mathoverflow.net/questions/209236).

## Ten statements in the Comparator check

This snapshot uses the Lean sources, lockfile and Comparator targets of the [v1.1.1 release](https://github.com/yxchen-leo/planar-cosine-sums/tree/4a5c1ca37f8cc30c78ec4d9b4cbe6bc480e0ec0b). The manuscript is revision 1.1.0. The [Palomar v1 record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000034&version=1) covers the first four declarations.

The six additions give a pointwise witness, attainment, direct comparison with the hexagon, two extremal formulations and the Fourier corollary. Each link opens the proof in the `PlanarCosineSumsClaim` namespace.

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

The fixed-size extremal statements take angles and phases in $[0,\pi)$ and allow zero coefficients. The pointwise, attainment and second-moment statements allow arbitrary real phases and apply at any size satisfying the normalization. Spatial averages use squares $[-T,T]^2$ as $T$ tends to infinity. The argument does not assert uniqueness of the hexagon.

## Reproducing the check

Run these commands from the repository root.

```sh
cd lean
lake exe cache get
lake build Solution
lake build Challenge
```

The [Comparator configuration](lean/comparator.json) selects all ten results. Only the independent challenge has proof placeholders. The solution imports the proof modules separately. The permitted axioms are `propext`, `Classical.choice` and `Quot.sound`.

The [module guide](lean/README.md) gives the import order. The [full release](https://github.com/yxchen-leo/planar-cosine-sums/tree/4a5c1ca37f8cc30c78ec4d9b4cbe6bc480e0ec0b) includes the article, computations and scripts to compare the statements, audit 50 declarations and replay the exported proof. See the [verification record](https://github.com/yxchen-leo/planar-cosine-sums/blob/4a5c1ca37f8cc30c78ec4d9b4cbe6bc480e0ec0b/verification/README.md).

## Sources and attribution

Daniel Soudry proposed the problem and the hexagonal example. strickvl contributed the statement, results through five directions and a lattice observation. brennanmceachran suggested the moment strategy in note 2499054. Earlier contributions include SirMacke and the separate finite averaging work of alan008.

The [earlier proof](https://github.com/lefttosolve2/open-math-agents/pull/292928) established the infimum bound and the hexagonal minimum. The [contribution history](https://github.com/yxchen-leo/planar-cosine-sums/blob/4a5c1ca37f8cc30c78ec4d9b4cbe6bc480e0ec0b/docs/contributions.md) describes the pointwise extension and lists earlier work. OpenAI Codex (GPT-6) assisted extensively with the research, proof development, formalization, computation, verification and writing. Chen Yanxi is the author and responsible maintainer. No independent peer review or priority determination is claimed.

This Lean snapshot is distributed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) and the [upstream notice](lean/UPSTREAM-NOTICE.txt). The separately linked manuscript is outside the software license.
