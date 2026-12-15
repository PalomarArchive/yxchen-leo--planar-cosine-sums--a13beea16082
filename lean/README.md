# Lean development

Lean 4.35.0 is fixed by [lean-toolchain](lean-toolchain). [lakefile.toml](lakefile.toml) pins Mathlib to [56a0058](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679). [lake-manifest.json](lake-manifest.json) records the dependency revisions.

## Entry points

- [Challenge.lean](Challenge.lean) imports Mathlib only and states 4 questions. Each deliberate `sorry` marks one proof obligation.
- [Solution.lean](Solution.lean) imports [PlanarCosineSums.lean](PlanarCosineSums.lean) and proves the same 4 statements using the development. It never imports the challenge.
- [comparator.json](comparator.json) names the 4 statements. It leaves no definition open for replacement. [audit.json](audit.json) adds 22 theorems and lists all 17 modules in build order.

The question and answer intentionally have matching names in separate environments. Import `PlanarCosineSums` to use the library or `Solution` to use the paper-facing declarations. Importing both question and answer in one environment would duplicate the declarations.

## Check locally

Run `lake exe cache get` and `lake build` here. The question module produces 4 expected placeholder warnings. From the repository root run `python scripts/check_lean.py` to reconstruct the modules in fresh storage, compare the theorem statements and replay the exported dependencies. See the [reproduction guide](../docs/reproducibility.md) for the trust assumptions and the optional Linux command.

## Module order

| Module | Direct imports |
| --- | --- |
| [PlanarCosineSums.Directions](PlanarCosineSums/Directions.lean) | `Mathlib` |
| [PlanarCosineSums.FiniteMeans](PlanarCosineSums/FiniteMeans.lean) | `PlanarCosineSums.Directions` |
| [PlanarCosineSums.PolynomialBounds](PlanarCosineSums/PolynomialBounds.lean) | `PlanarCosineSums.FiniteMeans` |
| [PlanarCosineSums.Gradient](PlanarCosineSums/Gradient.lean) | `PlanarCosineSums.PolynomialBounds` |
| [PlanarCosineSums.Moments](PlanarCosineSums/Moments.lean) | `PlanarCosineSums.Gradient` |
| [PlanarCosineSums.PeriodLattice](PlanarCosineSums/PeriodLattice.lean) | `PlanarCosineSums.Moments` |
| [PlanarCosineSums.Displacements](PlanarCosineSums/Displacements.lean) | `PlanarCosineSums.PeriodLattice` |
| [PlanarCosineSums.Orbits](PlanarCosineSums/Orbits.lean) | `PlanarCosineSums.Displacements` |
| [PlanarCosineSums.SharpBound](PlanarCosineSums/SharpBound.lean) | `PlanarCosineSums.Orbits` |
| [PlanarCosineSums.Hexagon](PlanarCosineSums/Hexagon.lean) | `PlanarCosineSums.SharpBound` |
| [PlanarCosineSums.Optimum](PlanarCosineSums/Optimum.lean) | `PlanarCosineSums.Hexagon` |
| [PlanarCosineSums.NoMinimum](PlanarCosineSums/NoMinimum.lean) | `PlanarCosineSums.Hexagon` |
| [PlanarCosineSums.RectMean](PlanarCosineSums/RectMean.lean) | `Mathlib` |
| [PlanarCosineSums.SecondMoment](PlanarCosineSums/SecondMoment.lean) | `PlanarCosineSums.Optimum`, `PlanarCosineSums.RectMean` |
| [PlanarCosineSums](PlanarCosineSums.lean) | `PlanarCosineSums.SecondMoment`, `PlanarCosineSums.NoMinimum` |
| [Solution](Solution.lean) | `PlanarCosineSums` |
| [Challenge](Challenge.lean) | `Mathlib` |
