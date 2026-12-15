# Theorem map

[Manuscript](../output/pdf/PlanarCosineSums.pdf) · [Lean project](../lean/README.md) · [Machine-readable map](../formalization.yaml)

Theorem 1.1, Remark 1.2 and Corollary 1.3. This includes realization for every N at least three, a nonattained infimum and convergence of spatial averages over expanding squares.

## Independent targets

[Challenge.lean](../lean/Challenge.lean) specifies 4 obligations. It imports Mathlib only. The corresponding declarations below are the proofs in [Solution.lean](../lean/Solution.lean). The checker compares types and referenced definitions in separate environments. The [configuration](../lean/comparator.json) permits no changes to definitions.

| Paper statement or proof step | Declaration and source |
| --- | --- |
| Theorem 1.1, optimal infimum at each allowed number of terms | [`PlanarCosineSumsClaim.optimum`](../lean/Solution.lean#L33) |
| Section 1, exact minimum of the hexagonal wave | [`PlanarCosineSumsClaim.hexagon`](../lean/Solution.lean#L36) |
| Corollary 1.3, two spatial limits and inequality | [`PlanarCosineSumsClaim.second_moment`](../lean/Solution.lean#L39) |
| Remark 1.2, example without a minimum | [`PlanarCosineSumsClaim.no_minimum`](../lean/Solution.lean#L47) |

## Other audited declarations

Each of these 22 declarations is also checked for its axioms and included in the exported solution. A reference to a section identifies the part of the argument that the declaration supports. It does not imply that all text or calculations in that section have been formalized.

| Paper statement or proof step | Declaration and source |
| --- | --- |
| Theorem 1.1, original benchmark comparison | [`OMA.S_mo_209236.main`](../lean/PlanarCosineSums/Hexagon.lean#L197) |
| Section 2, upper and gradient estimates | [`HexWave.gradient`](../lean/PlanarCosineSums/Gradient.lean#L268) |
| Section 3, short vectors in the period calculation | [`HexWave.small_pair`](../lean/PlanarCosineSums/PeriodLattice.lean#L102) |
| Sections 4 and 7, positivity of the auxiliary cubic | [`HexWave.cubic_pos`](../lean/PlanarCosineSums/Displacements.lean#L215) |
| Section 4, directional cosine estimate | [`HexWave.dir_mean`](../lean/PlanarCosineSums/Displacements.lean#L245) |
| Sections 4 and 5, minimum of the two remaining terms | [`HexWave.min_two`](../lean/PlanarCosineSums/Orbits.lean#L87) |
| Sections 4 to 6, score bound for a small class | [`HexWave.class_small`](../lean/PlanarCosineSums/Orbits.lean#L252) |
| Sections 5 and 6, class estimate with a maximal coefficient | [`HexWave.max_score`](../lean/PlanarCosineSums/SharpBound.lean#L90) |
| Sections 5 and 6, bound applied to every class | [`HexWave.all_score`](../lean/PlanarCosineSums/SharpBound.lean#L106) |
| Section 6, normalized wave bound | [`HexWave.wave_bound`](../lean/PlanarCosineSums/SharpBound.lean#L125) |
| Theorem 1.1, general upper bound | [`HexWave.bottom_bound`](../lean/PlanarCosineSums/Hexagon.lean#L145) |
| Section 1, hexagonal lower bound | [`HexWave.hex_low`](../lean/PlanarCosineSums/Hexagon.lean#L167) |
| Section 1, sharpness of the hexagonal example | [`HexWave.hex_best`](../lean/PlanarCosineSums/Hexagon.lean#L179) |
| Theorem 1.1, realization for every allowed N | [`HexWave.Example.optimum`](../lean/PlanarCosineSums/Optimum.lean#L88) |
| Remark 1.2, valid parameters | [`NonattainingWave.admissible`](../lean/PlanarCosineSums/NoMinimum.lean#L27) |
| Remark 1.2, exact infimum of the example | [`NonattainingWave.infimum`](../lean/PlanarCosineSums/NoMinimum.lean#L104) |
| Remark 1.2, absence of a minimizer | [`NonattainingWave.no_minimum`](../lean/PlanarCosineSums/NoMinimum.lean#L120) |
| Corollary 1.3, vanishing mean of the wave | [`SquareWave.mean_wave`](../lean/PlanarCosineSums/SecondMoment.lean#L35) |
| Corollary 1.3, mean of the squared wave | [`SquareWave.mean_square`](../lean/PlanarCosineSums/SecondMoment.lean#L60) |
| Corollary 1.3, identities for shifts and scalings | [`SquareWave.moments`](../lean/PlanarCosineSums/SecondMoment.lean#L77) |
| Corollary 1.3, spatial second-moment bound | [`SquareWave.sharp_bound`](../lean/PlanarCosineSums/SecondMoment.lean#L115) |
| Corollary 1.3, realization of equality | [`SquareWave.equality`](../lean/PlanarCosineSums/SecondMoment.lean#L154) |

## Scope and separate calculations

We use the infimum because even finite sums can fail to attain it. The maximizing triple does attain it. Signed amplitudes and phases in [0, π) allow arbitrary phases. Extra coefficients may be zero. Uniqueness of the extremizer is outside the claim.

| Paper material | How to check it |
| --- | --- |
| Section 7, independent arithmetic | The Python calculations are separate checks. The formal development proves its scalar comparisons within Lean. |

The rational computation verifies the scalar comparisons, including Bernstein coefficients on 64 subintervals and a short lattice-vector enumeration. Lean proves the inequalities without consuming this Python output.

See [computation notes](../computations/README.md) and the [verification record](../verification/README.md).
