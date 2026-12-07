<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1b2a,55:1b3a5c,100:2e5d7d&height=190&section=header&text=Koussay%20Mansouri&fontSize=46&fontColor=f2efe9&fontAlignY=36&desc=Mathematical%20physics%20%C2%B7%20Kinetic%20theory%20%C2%B7%20Computational%20fluid%20and%20thermal%20science&descSize=16&descAlignY=58" width="100%" alt="Koussay Mansouri"/>

**Master's student, Université Polytechnique Hauts-de-France / INSA Hauts-de-France (Valenciennes, France)**

[![ORCID](https://img.shields.io/badge/ORCID-0009--0001--1723--3324-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/0009-0001-1723-3324)
[![HAL](https://img.shields.io/badge/HAL-preprints-B03532?style=flat-square)](https://hal.science/hal-05875833)
[![Zenodo](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24292676-1682D4?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.24292676)
[![Email](https://img.shields.io/badge/Email-koussay.mansouri%40uphf.fr-2e5d7d?style=flat-square&logo=maildotru&logoColor=white)](mailto:koussay.mansouri@uphf.fr)

</div>

---

I work on the question **"what do the data actually determine?"** — from kinetic theory to measurement. My research
combines rigorous analysis (identifiability, bounds, proofs checked symbolically and, where possible, in Lean 4) with
first-principles computation and simulation, and every published number comes with the code that produces it.

---

## Research

<table>
<tr>
<td width="50%" valign="top">

### Phonon hydrodynamics in thin films

**What static first-principles data determine about a heat-flux relaxation time, and what a thermoreflectance
experiment can measure.**

- The Cattaneo (slope-matched) relaxation time is bounded below by static data but not above; in the
  relaxation-time approximation it **diverges with the wave-vector mesh** for an infrared exponent α ≥ d/2,
  while the conductivity converges.
- For AlN films a film-regularized time is mesh-stable, with certified uncertainty ranges.
- In frequency-domain thermoreflectance the relaxation time is invisible; the measurable combination is
  δ = τ<sub>R</sub> − τ<sub>ℓ</sub>, found **negative** for 300–500 nm AlN films.
- A companion paper proves which four depth-invariant combinations front-face data identify, and when.

**Papers**
- *Cattaneo time of conserving phonon closures: static-data bounds, infrared divergence and thermoreflectance of
  AlN films* — preprint, [HAL hal-05875833](https://hal.science/hal-05875833) (2026)
- *Front-face thermal impedance of Cattaneo and Guyer–Krumhansl films: identifiability, Fourier resonance and
  admissible interface laws* — under review, *Inverse Problems* · [HAL hal-05875834](https://hal.science/hal-05875834)

[Code and data](https://github.com/Koussay17/Phonon-Hydrodynamics-Hyperbolic-Structure-and-the-Spectral-inverse-problem-in-Thin-Films) ·
[Zenodo archive](https://doi.org/10.5281/zenodo.24292676)

</td>
<td width="50%" valign="top">

<img src="assets/phonon-memory-time.png" width="100%" alt="Memory time of AlN versus wave-vector mesh: bulk values grow, film values converge"/>
<sub>Bulk memory time keeps growing with the mesh; the film-regularized time converges (AlN, 300 K).</sub>

<img src="assets/fdtr-setup.png" width="100%" alt="Model FDTR experiment: Au transducer, AlN film, sapphire substrate"/>
<sub>Model frequency-domain thermoreflectance experiment used to test what is measurable.</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Blood as a complex fluid in forensic free-surface flows *(in progress)*

**What a bloodstain determines about the drop that made it.**

- Shear thinning and yield stress change stain observables by less than about 1 %, shown independently by scaling,
  a Monte Carlo regime map and direct simulation (Basilisk, adaptive VOF).
- Width and length of a stain do not determine drop size, speed and angle; adding the stain volume makes the
  inversion unique, with explicit error amplification factors.
- Goal: the first identifiability and uncertainty analysis of bloodstain reconstruction.

</td>
<td width="50%" valign="top">

<img src="assets/blood-drop-spreading.png" width="100%" alt="Simulated spreading of a blood drop: Newtonian and shear-thinning models coincide"/>
<sub>Simulated spreading of a 2 mm blood drop at 4 m/s: Newtonian and shear-thinning models are indistinguishable.</sub>

</td>
</tr>
</table>

---

## Research notes

Each note comes with its own code. All are being revised (English versions, convergence studies, extended
verification).

| Topic | Repository |
|---|---|
| Non-singular cosmological bounce with string (α′) corrections | [cosmological bounce](https://github.com/Koussay17/Non-Singular-Cosmological-Bounce-String-Corrections-Duality-Thresholds-and-Global-Dynamics) |
| Two-stream instability in the Vlasov–Poisson system, Penrose criterion, particle-in-cell | [Vlasov–Poisson](https://github.com/Koussay17/Vlasov-Poisson-Two-Stream-Instability-Landau-Response-Penrose-Criterion-and-PIC-Verification) |
| Inviscid shear-flow instability: exact theorems and Kelvin–Helmholtz modes | [shear flow](https://github.com/Koussay17/Inviscid-Shear-Flow-Instability-Rayleigh-Theory-Kelvin-Helmholtz-Modes-and-Numerical-Verificatio) |
| Symplectic integration, modified Hamiltonian and KAM tori | [symplectic integration](https://github.com/Koussay17/Symplectic-Integration-Hamiltonian-Modified-Dynamics-Chaos-KAM-and-Long-Time-Accuracy) |
| Fourier modal method for gratings: Li's factorization rules | [Fourier modal method](https://github.com/Koussay17/Fourier-Modal-Diffraction-Li-Factorization-Rules-Convergence-and-Edge-Singularities) |
| Hyperbolic conservation laws: weak solutions, shocks and entropy | [conservation laws](https://github.com/Koussay17/Hyperbolic-Conservation-Laws-Weak-Solutions-Shock-Waves-Entropy-and-Compressible-Flow) |
| Turbulence: the four-fifths law and anomalous exponents | [turbulence](https://github.com/Koussay17/Turbulence-Structure-Functions-Kolmogorov-Four-Fifths-Law-Dissipative-Anomaly-and-Intermittency) |
| Nonholonomic mechanics of rolling: holonomy and attractors | [nonholonomic mechanics](https://github.com/Koussay17/Nonholonomic-Mechanics-Geometric-Constraints-Lie-Brackets-Holonomy-and-Dynamical-Attractors) |
| From Boltzmann to Navier–Stokes: Chapman–Enskog and lattice Boltzmann | [Boltzmann to Navier–Stokes](https://github.com/Koussay17/Boltzmann-to-Navier-Stokes-Chapman-Enskog-Gauss-Hermite-Quadrature-and-Lattice-Boltzmann) |
| Capillary retraction of viscoelastic films: Taylor–Culick, Oldroyd-B and FENE-P | [viscoelastic retraction](https://github.com/Koussay17/Viscoelastic-Film-Retraction-Taylor-Culick-Dynamics-Oldroyd-B-Singularity-and-FENE-P-Regularization) |

---

## Methods and tools

**Analysis** — asymptotics, spectral and operator theory, identifiability and inverse problems, kinetic theory
(Boltzmann, Vlasov), hyperbolic PDEs · **Verification** — SymPy, Mathematica, Lean 4 / Mathlib, interval and ball
arithmetic · **Computation** — first-principles phonon transport (Quantum ESPRESSO, phono3py), Basilisk (VOF,
adaptive meshes), particle-in-cell, lattice Boltzmann, finite volumes, Monte Carlo and Bayesian inference

![Python](https://img.shields.io/badge/Python-2e5d7d?style=flat-square&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-2e5d7d?style=flat-square&logo=c&logoColor=white)
![LaTeX](https://img.shields.io/badge/LaTeX-2e5d7d?style=flat-square&logo=latex&logoColor=white)
![Lean](https://img.shields.io/badge/Lean_4-2e5d7d?style=flat-square)
![Basilisk](https://img.shields.io/badge/Basilisk-2e5d7d?style=flat-square)
![Linux](https://img.shields.io/badge/Linux-2e5d7d?style=flat-square&logo=linux&logoColor=white)

---

<div align="center">

<sub>Koussay Mansouri · <a href="https://orcid.org/0009-0001-1723-3324">ORCID</a> · <a href="mailto:koussay.mansouri@uphf.fr">koussay.mansouri@uphf.fr</a></sub>

</div>
