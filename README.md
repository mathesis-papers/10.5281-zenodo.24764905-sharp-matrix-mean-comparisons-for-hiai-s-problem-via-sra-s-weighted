# Sharp matrix mean comparisons for Hiai's problem via Sra's weighted inequality

**Authors:** Haobo Ma, Wenlin Zhang

For Hiai's Problem 4.15 (arXiv:2508.20309v2, §4.3, p. 26), we sharpen Sra's weighted singular-value inequality (2026, Theorem 1.1) by an inertia argument and determine the exact comparison ranges for the weighted Rényi and arithmetic power means. At weight 0<α<1, componentwise eigenvalue order and weak majorization hold for positive semidefinite matrices of all sizes exactly when q≥α(1−α)p, and trace order exactly when q≥min{1,α(1−α)p}. Rank-one pairs already give the obstructions in dimension two. Log-majorization transfers the bound to the spectral geometric means in Hiai's Problems 4.31 and 4.39.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24764906](https://doi.org/10.5281/zenodo.24764906)
- Concept DOI: [https://doi.org/10.5281/zenodo.24764905](https://doi.org/10.5281/zenodo.24764905)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [hiai-2025-problem-4-15-sharp-weighted-lin](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hiai-2025-problem-4-15-sharp-weighted-lin?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp matrix mean comparisons for Hiai's problem via Sra's weighted inequality. Mathesis, version 3. https://doi.org/10.5281/zenodo.24764906

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2c58dab113fafc7e08241eb40e2087753d2d5682/D5/S3/Quantum/Matrix/SharpWeightedLin/Settlement.lean#L922) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2c58dab113fafc7e08241eb40e2087753d2d5682/D5/S3/Quantum/Matrix/SharpWeightedLin/Settlement.lean#L922) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2c58dab113fafc7e08241eb40e2087753d2d5682/D5/S3/Quantum/Matrix/SharpWeightedLin/Settlement.lean#L922) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2c58dab113fafc7e08241eb40e2087753d2d5682/D5/S3/Quantum/Matrix/SharpWeightedLin/Settlement.lean#L922) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
