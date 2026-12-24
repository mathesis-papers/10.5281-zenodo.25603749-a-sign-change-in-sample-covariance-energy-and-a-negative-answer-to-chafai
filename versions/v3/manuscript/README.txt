Sample-covariance logarithmic energy

Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Compile note.tex with Tectonic 0.17.0 using
    tectonic --untrusted note.tex
or run pdflatex -halt-on-error note.tex twice. The references are in note.tex.
The document uses Latin Modern, AMS packages, booktabs, array, geometry,
hyperref and xurl. Run python3 verify.py using the standard library and
compare the output with verification.json.

Theorem 1 gives the weighted sum of squared masses for any finite centered
unit-variance entry law and the sparse Bernoulli estimate. Corollary 2
answers Chafaï, Dadoun and Youssef's Question 1.3 (arXiv:2212.06090v2,
page 4) negatively and gives finite increasing chains. The formal result
SampleCovarianceLogEnergyRefutation.result negates the universal conjunction
of nonincrease and convergence using p=1/256. The atom formula, sparse
estimate and finite chains have written proofs.

The checker uses exact arithmetic for the two-point moments, the bounds
101/128 and 119/128, their gap 9/64 and the threshold 1/112. It compares
specialized determinant products in dimensions 1 through 12, checks the
rational adjacent gap identity for n=2 through 100 and computes the
characteristic polynomial by Newton identities for each d=2 through 12,
0 <= k < d and p=1/(j d²) for j=1,2,3. These 231 matrices are the
scaled matching representatives in Section 5. The small-noise inequalities
hold for sufficiently small positive noise depending on the parameters.
