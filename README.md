# Additive Gaps for Clique Partitions and Covers

Juan Pablo Traverso Gianini · Preprint 1.0 · December 28, 2026

| Edition | PDF | Source | Online text |
|---|---|---|---|
| English | [Read](preprints/ADDITIVE_GAPS/01_manuscript/gaps-en.pdf) | [LaTeX](preprints/ADDITIVE_GAPS/01_manuscript/gaps-en.tex) | [Markdown](preprints/ADDITIVE_GAPS/01_manuscript/gaps-en.md) |
| Español | [Leer](preprints/ADDITIVE_GAPS/01_manuscript/gaps-es.pdf) | [LaTeX](preprints/ADDITIVE_GAPS/01_manuscript/gaps-es.tex) | [Markdown](preprints/ADDITIVE_GAPS/01_manuscript/gaps-es.md) |

**DOI** [https://doi.org/10.5281/zenodo.25716370](https://doi.org/10.5281/zenodo.25716370)  

**alphaXiv** [https://www.alphaxiv.org/abs/2612.additive-gaps-clique-partitions-covers](https://www.alphaxiv.org/abs/2612.additive-gaps-clique-partitions-covers)

**Repository** [https://github.com/jtraverso/additive-clique-gaps](https://github.com/jtraverso/additive-clique-gaps)

## Results

For every graph of order $n\ge2$, put $L=\log_2^* n$ and $z=\ln(L+2)$. Theorem 1.1 gives

$$
0\le\operatorname{cp}(G)-\operatorname{cp}^*(G)
\le\left(\frac{3z}{4}+\frac{\ln z}{4}+\frac{45}{8}\right)\frac{n^2}{L}.
$$

Theorem 1.2 gives a uniform bound when costs depend on clique order. Theorem 1.3 disproves [Conjecture 5.2 of Balogh et al.](https://arxiv.org/pdf/2412.05522#page=32). For each $t\ge2$ and each positive multiple $n$ of $5t$, a connected graph of clique number $t+1$ has an additive gap $n^t/(10t^t)$ for covering $t$-cliques. Its gap for exact decomposition is zero.

## Proofs and checks

Appendix C in each language gives the correspondence with Lean. The [frozen Lean and Certo archive](preprints/ADDITIVE_GAPS/05_formalization/Additive-Gaps-Lean-Certo-1.0.zip) contains the numerical results. The [additional Lean proof](preprints/ADDITIVE_GAPS/06_proof_ledger/Structure.lean) establishes the connectedness and clique number asserted in Theorem 1.3.

- [Reproduction instructions](preprints/ADDITIVE_GAPS/REPLAY.md) and [internal audit](preprints/ADDITIVE_GAPS/02_validation/AUDIT_RESULT.json)
- [Axiom inventory](preprints/ADDITIVE_GAPS/06_proof_ledger/axioms.json) and [finite examples](preprints/ADDITIVE_GAPS/02_validation/fibers.json)
- [Bibliographic review](preprints/ADDITIVE_GAPS/02_validation/PRIORITY.md) and [reference records](preprints/ADDITIVE_GAPS/02_validation/references.json)
- [SHA-256 manifest](preprints/ADDITIVE_GAPS/04_integrity/SHA256SUMS) and [licenses](LICENSE.md)

[Complete edition](archives/additive-clique-gaps-v1.0.zip) · [Release notes](RELEASE_NOTES.md) · [Citation](CITATION.cff)
