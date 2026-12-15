# Exact computations

The polynomial test converts five polynomials to Bernstein form on 64 equal intervals and checks a cubic quotient for the directional cosine sum. Its integer outputs are floors in millionths. The scalar test recomputes the derivative, enumerates the short lattice vectors, and checks the trigonometric and quadratic comparisons with rational endpoints. See Section 7. All computations use the standard library. The Lean proof makes its own comparisons.

From the repository root, use a regular Python interpreter with assertions enabled.

```sh
python -B scripts/check_computations.py
```

The script runs `finite.py` from this directory and compares its entire output with `expected.txt`.
