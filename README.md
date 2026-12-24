# A sign change in sample-covariance energy and a negative answer to Chafaï, Dadoun and Youssef’s monotonicity question

**Authors:** Haobo Ma, Wenlin Zhang

Extending Assiotis’s clustering argument (2026, Theorem 1.2) to Gram spectra, we answer Chafaï, Dadoun and Youssef’s Question 1.3 (page 4, arXiv:2212.06090v2) negatively by constructing smooth entry laws for which sample-covariance logarithmic energy increases. For independent circular Gaussian smoothing of any finitely supported, centered, unit-variance complex entry law, the coefficient of the logarithmic divergence is the sum of the squared masses of the unperturbed mean spectrum, counting the squared mass at zero twice. For standardized Bernoulli entries of parameter p, the difference of these coefficients in dimensions n+1 and n is 4(1−n²p)/n² + O(n⁻³) when n²p stays bounded. A single smooth law can give strict increases from dimension two through any prescribed finite dimension.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25603750](https://doi.org/10.5281/zenodo.25603750)
- Concept DOI: [https://doi.org/10.5281/zenodo.25603749](https://doi.org/10.5281/zenodo.25603749)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [chafai-dadoun-youssef-sample-covariance-log-energy](https://mathesis-omega-research.apps.chrono-ai.fun/papers/chafai-dadoun-youssef-sample-covariance-log-energy?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A sign change in sample-covariance energy and a negative answer to Chafaï, Dadoun and Youssef’s monotonicity question. Mathesis, version 3. https://doi.org/10.5281/zenodo.25603750

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0290b2367e7d9a69d8e7f7ef98aa6a0b0aa3d6a0/D5/S3/Analytic/Probability/SampleCovarianceLogEnergyRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0290b2367e7d9a69d8e7f7ef98aa6a0b0aa3d6a0/D5/S3/Analytic/Probability/SampleCovarianceLogEnergyRefutation.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0290b2367e7d9a69d8e7f7ef98aa6a0b0aa3d6a0/D5/S3/Analytic/Probability/SampleCovarianceLogEnergyRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
