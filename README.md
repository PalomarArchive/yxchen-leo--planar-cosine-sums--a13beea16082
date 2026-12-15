# The optimal infimum of a planar cosine sum

[Companion paper, v1.0.0](https://github.com/yxchen-leo/planar-cosine-sums/blob/b40a3270e5faf67ef2abd43aa6b40c6863cfd89b/output/pdf/PlanarCosineSums.pdf) · [Statement map](formalization.yaml) · [Challenge](lean/Challenge.lean) · [Solution](lean/Solution.lean)

Among sums of $N\ge3$ cosines on the plane with distinct unit directions modulo sign and real coefficients whose squares sum to one,
$$
\max_{a,\theta,\phi}\inf_{z\in\mathbb R^2}\sum_i a_i\cos(u_i\cdot z+\phi_i)=-\frac{\sqrt{3}}2.
$$
A hexagonal triple with equal coefficients attains the value. Further directions may have coefficient zero. A nonnegative shift satisfies the sharp second-moment bound with factor $5/3$.

## Scope

Theorem 1.1, Remark 1.2 and Corollary 1.3. This includes realization for every N at least three, a nonattained infimum and convergence of spatial averages over expanding squares.

We use the infimum because even finite sums can fail to attain it. The maximizing triple does attain it. Signed amplitudes and phases in [0, π) allow arbitrary phases. Extra coefficients may be zero. Uniqueness of the extremizer is outside the claim.

## Reading the independent statements

The [Comparator configuration](lean/comparator.json) selects the following results, in this order.

The plane is the real product space with two coordinates. A direction and its negative are represented by a single angle modulo π.

- `PlanarCosineSumsClaim.optimum`. For every $N\ge3$, the set `values N` has greatest element $-\sqrt{3}/2$. Each member is the infimum of the range of `wave` on the entire plane. The angles and phases are in $[0,\pi)$, only the angles must be distinct, and the real coefficients have squared sum one. Each direction has frequency one. Each wave is bounded and has nonempty range.

- `PlanarCosineSumsClaim.hexagon`. The explicit function `hex` has equal coefficients $1/\sqrt{3}$ and phases zero at angles $0,\pi/3,2\pi/3$. Its range has least element $-\sqrt{3}/2$.

- `PlanarCosineSumsClaim.second_moment`. For any finite number of distinct directions as above, with unrestricted real phases, normalized amplitudes, $r\ge0$ and $b+rU$ nonnegative everywhere, the first and second spatial averages tend to $b$ and $b^2+r^2/2$. The latter is at most $5b^2/3$. Here `mean` is the iterated integral over $[-T,T]^2$ divided by $4T^2$ as $T\to+\infty$. Constant functions with $r=0$ are included.

- `PlanarCosineSumsClaim.no_minimum`. Some admissible triple of waves has infimum $-\sqrt{3}$ and no point realizing that infimum. This explains the replacement of the minimum in the original question by an infimum.

The challenge states 4 proof obligations. Its placeholders are intentional. The solution imports the proof modules separately. Only `propext`, `Classical.choice` and `Quot.sound` are permitted. They express propositional extensionality, classical choice and soundness of quotients. The [statement map](formalization.yaml) records the correspondence with the paper, assumptions and items outside the formal proof.

## Verification

Use Lean 4.35.0 with the checked-in Lake manifest. Run the following from the directory containing `lakefile.toml`.

```sh
lake exe cache get
lake build Solution
lake build Challenge
```

## Sources and contributions

[Original question or sequence](https://mathoverflow.net/questions/209236) · [Earlier public record](https://github.com/lefttosolve2/open-math-agents/pull/292928)

Daniel Soudry proposed the problem and the hexagonal example. strickvl contributed the statement, results through five directions and a lattice observation. brennanmceachran suggested the moment strategy in note 2499054. Earlier contributions include SirMacke and the separate finite averaging work of alan008.

The question and the proposed extremizer come from the original discussion. The unrestricted frequency configurations and the distinction between infimum and minimum are central to the extremal problem in harmonic analysis. The spatial moment statement also applies outside the extremizing example.

The modules exhibit a maximizing configuration for each allowed number of directions, treat an infimum without a minimum, and establish spatial moment limits and equality. The proof of the bound uses exact finite averages. The spatial limit statements use integrals.

The linked paper and the code in this repository were developed together. The code reorganizes and extends the earlier development in the same account. It retains the external contributions and ports the earlier work to the stated toolchain. Priority for the result as a whole has not been established.

See also the [earlier standalone formalization](https://github.com/yxchen-leo/open-math-agents/tree/344f1035f5f452ac63df7271c663255e13bd86f4/research/mo-209236) and the [detailed attribution](https://github.com/yxchen-leo/planar-cosine-sums/blob/b40a3270e5faf67ef2abd43aa6b40c6863cfd89b/docs/contributions.md).

OpenAI Codex (GPT-6) was used extensively in the research, proof development, formalization, computation, verification and writing. The human author and responsible maintainer is Chen Yanxi. The reported checking comprised machine verification and a Codex review of the statements against the manuscript. No independent human review or endorsement is claimed.

## License

The files in this snapshot are distributed under [Apache-2.0](LICENSE). See the [notice](NOTICE) and the [upstream notice](lean/UPSTREAM-NOTICE.txt). The separately linked paper is outside this distribution.
