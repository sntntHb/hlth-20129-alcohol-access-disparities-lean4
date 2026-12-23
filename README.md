# HLTH-20129: Lean 4 Mathematical Model Formalization for HLTH-20129: HLTH-20129: Formal Intersectional Disparity Theory for Alcohol Misuse Service Access (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20129-alcohol-access-disparities-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20129-alcohol-access-disparities-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25473653.svg)](https://doi.org/10.5281/zenodo.25473653)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20129** (Jennifer I. Manuel, *"The Grand Challenge of Reducing Gender and Racial/Ethnic Disparities in Service Access and Needs Among Adults with Alcohol Misuse"*, *Journal of Social Work Practice in the Addictions*, Vol. 17, Issues 1–2, pp. 10–35, 2017, `doi:10.1080/1533256x.2017.1302887`).

## Main Formalized Theorems (`AlcoholAccessDisparitiesResolution.lean`)
1. `unmet_need_access_equivalence`: Exact conservation $G/N = 1 - U/N$ and strict equivalence between access disparities and relative unmet-need excess.
2. `intersectional_2x2_decomposition_and_threshold`: Exact $2 \times 2$ gender $\times$ race/ethnicity additive-vs-multiplicative decomposition and structural double-jeopardy threshold $\theta > a_{00}(1-r_G)(1-r_R)$.
3. `three_stage_aud_cascade_telescoping` & `bottleneck_elasticity_dominance`: Exact 3-stage AUD service-cascade gap telescoping and strict bottleneck elasticity dominance.
4. `inverse_care_proportional_widening_vs_targeted_closure` & `aggregate_unmet_need_reduction`: Proof that uniform proportional expansion widens absolute access gaps whereas targeted enabling investment strictly closes gaps and lowers aggregate unmet need (`finSum`).
5. `aud_intersectional_disparity_witness`: Concrete verified `RatQ` intersectional double-jeopardy witness.

## Verification
```bash
lean -o AlcoholAccessDisparitiesResolution.olean AlcoholAccessDisparitiesResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25473653`](https://doi.org/10.5281/zenodo.25473653)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25473652`](https://doi.org/10.5281/zenodo.25473652)

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
