# Exact generating functions for Mahonian superdiagonals

[![Exact diagnostic](https://github.com/DannyExperiments/mahonian-superdiagonals/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/mahonian-superdiagonals/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/mahonian-superdiagonals/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/mahonian-superdiagonals/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/mahonian-superdiagonals/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/mahonian-superdiagonals/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/mahonian-superdiagonals/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/mahonian-superdiagonals/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24721904-blue)](https://doi.org/10.5281/zenodo.24721904)

For every integer $i\ge 1$, $x^i S_{-i}(x)-S_0(x)C(x)^{-i}=P_i(x)/(1-x)^i$, where $P_i\in\mathbb Z[x]$ has exact degree $3i-2$. Its leading coefficient is $(-1)^i$ for $i\ge2$, and $P_1=-1+2x$.

[Full manuscript](paper/main.pdf) · [Q4430 proof](proof/Q4430.md) · [Original source](https://doi.org/10.37236/12075) · [Literature for Q4430](audits/LITERATURE.md)

The all-offset identity has a distinct finite-product correction. The original diagonal transform and the previously known formulas below the main diagonal supply the starting point.

## Explore the worked example

![The inverse-product correction](figures/guide.gif)

At offset four, two omitted parts require at least 2(n+1) inversions. The last contributing row is n=2. At that row only the partition (3,3) reaches the bound, producing the top term of the finite correction.

[Open the offline interactive guide](figures/guide.html)

## Verification

The Lean scope is the contribution and cutoff indices for the first possible multiple-part correction. [Replay instructions](REPRODUCIBILITY.md) · [Internal mathematical review](audits/REFEREE.md) · [AI assistance](AI_DISCLOSURE.md)
