# The variance of stationary Gaussian zero counts without mixing

Zhouding Liu · 27 December 2026 · AI-assisted research preprint without independent peer review.

[PDF](Zeroes.pdf) · [LaTeX](Zeroes.tex) · [Machine-readable theorem](result.json) · [Citation](CITATION.cff)

## Original conjecture

Eran Assaf, Jeremiah Buckley and Naomi Feldheim, [An asymptotic formula for the variance of the number of zeroes of a stationary Gaussian process](https://doi.org/10.1007/s00440-023-01218-4), Probability Theory and Related Fields 187 (2023), 999–1036. See [the published full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10628032/) after (7), or [arXiv:2101.04052](https://arxiv.org/abs/2101.04052) after (8).

## Claim and scope

The manuscript proves the **strong form**, hence the weak form, of the conjecture concerning estimate (5). Both formulations are treated together. Under the original finite-variance (Geman) condition for a nondegenerate centered real stationary Gaussian process, normalize $r(0)=1$ and $\sigma^2=-r''(0)$. Then

$$\operatorname{Var}N(T)\asymp T\int_0^T(1-t/T)\big(r(t)+r''(t)/\sigma^2\big)^2\,dt.$$

No mixing assumption is imposed. The lower bound is due to Assaf, Buckley and Feldheim, Proposition 11 in print.

* If all atoms are confined to the two distinguished frequencies and have total mass a, the superlinear asymptotic has coefficient $\sigma^2/(\pi^2(1-a^2))$ in front of the displayed right side.
* The weighted square-integrability condition is necessary and sufficient for a positive finite limiting variance per unit time.
* Adding any fixed mass below one at the critical frequency pair preserves the growth order. For a nonatomic starting spectrum of superlinear variance the limiting variance ratio is $(1-\theta)/(1+\theta)$.

The proof isolates a bounded endpoint term in the two-point Kac–Rice formula and uses an additive energy estimate. The Fourier lemma is shared with [the companion winding paper](https://github.com/ffxrqyzby954-create/Buckley-Feldheim-Winding-Limit-Laws) and is proved here as well.

Run python3 check.py for finite tests of the tangent subtraction, critical-frequency coefficient and triangular Fourier identity. These checks do not establish the asymptotic proof.

Search terms include Assaf Buckley Feldheim strong conjecture, weak form, Gaussian zero counts, zero crossings, second Wiener chaos, Geman condition, variance without mixing, critical spectral atom and Freiman theorem.
