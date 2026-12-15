# Proof outline

[Read the manuscript](../output/pdf/PlanarCosineSums.pdf) · [Original question](https://mathoverflow.net/questions/209236) · [Declaration index](theorem-map.md)

Among sums of $N\ge3$ cosines on the plane with distinct unit directions modulo sign and real coefficients whose squares sum to one,

$$
\max_{a,\theta,\phi}\inf_{z\in\mathbb R^2}\sum_i a_i\cos(u_i\cdot z+\phi_i)=-\frac{\sqrt{3}}2.
$$

A hexagonal triple with equal coefficients attains the value. Further directions may have coefficient zero. A nonnegative shift satisfies the sharp second-moment bound with factor $5/3$.

## Argument

1. If the desired bound fails, scale and shift the sum to obtain a positive wave. A gradient inequality and averages of products force a lower bound on a combination of moments.

2. Group directions by their angles modulo π/3. Periods of a single class isolate that class and give two-point tests for the remaining terms. Separate estimates for small and large classes contradict the moment bound.

3. The hexagonal sum is a squared modulus plus a constant. A different three-term example uses an irrational direction and has no minimum. Integrating the characters over squares yields the sharp factor 5/3.

## Source sections

- [1. The extremal value](../paper/sections/01-extremum.tex)
- [2. A gradient estimate forces a moment inequality](../paper/sections/02-gradient.tex)
- [3. One class of frequencies and its period lattice](../paper/sections/03-period-lattice.tex)
- [4. Two points constrain the mass of each class](../paper/sections/04-two-points.tex)
- [5. The mass of each class is less than 16/25](../paper/sections/05-large-class.tex)
- [6. The moment contradiction](../paper/sections/06-moments.tex)
- [7. Exact arithmetic for the analytic estimates](../paper/sections/07-arithmetic.tex)
- [8. Formal verification and provenance](../paper/sections/08-formalization.tex)

## Checking the result

The rational computation verifies the scalar comparisons, including Bernstein coefficients on 64 subintervals and a short lattice-vector enumeration. Lean proves the inequalities without consuming this Python output.

We use the infimum because even finite sums can fail to attain it. The maximizing triple does attain it. Signed amplitudes and phases in [0, π) allow arbitrary phases. Extra coefficients may be zero. Uniqueness of the extremizer is outside the claim.

The [replication programs](../computations/README.md) document their inputs and methods. See [reproduction](reproducibility.md) for the checks on the Lean development and manuscript.
