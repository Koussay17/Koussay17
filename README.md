<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img src="assets/banner.svg" width="100%" alt="Koussay Mansouri — mathematical physics, kinetic theory, computational fluid and thermal science">
</picture>

**Master's student, Université Polytechnique Hauts-de-France / INSA Hauts-de-France (Valenciennes, France)**

[![ORCID](https://img.shields.io/badge/ORCID-0009--0001--1723--3324-A6CE39?style=for-the-badge&logo=orcid&logoColor=white)](https://orcid.org/0009-0001-1723-3324)
[![HAL](https://img.shields.io/badge/HAL-preprints-B03532?style=for-the-badge)](https://hal.science/hal-05875833)
[![Zenodo](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24292676-1682D4?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.24292676)
[![Email](https://img.shields.io/badge/Email-koussay.mansouri%40uphf.fr-2e5d7d?style=for-the-badge&logo=maildotru&logoColor=white)](mailto:koussay.mansouri@uphf.fr)

</div>

---

I work on the question **"what do the data actually determine?"** — from kinetic theory to measurement. My research
combines rigorous analysis (identifiability, bounds, proofs checked symbolically and, where possible, in Lean 4) with
first-principles computation and simulation, and every published number comes with the code that produces it.

---

## Research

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

<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/phonon-memory-time-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/phonon-memory-time-light.png"><img src="assets/phonon-memory-time-light.png" width="48%" alt="Memory time of AlN versus wave-vector mesh: bulk values grow, film values converge"></picture>&nbsp;&nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/fdtr-setup-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/fdtr-setup-light.png"><img src="assets/fdtr-setup-light.png" width="48%" alt="Model FDTR experiment: Au transducer, AlN film, sapphire substrate"></picture>
</p>
<p align="center"><sub>Left: the bulk memory time keeps growing with the mesh while the film-regularized time converges (AlN, 300 K). Right: the model frequency-domain thermoreflectance experiment used to test what is measurable.</sub></p>

### Blood as a complex fluid in forensic free-surface flows *(in progress)*

**What a bloodstain determines about the drop that made it.**

- Shear thinning and yield stress change stain observables by less than about 1 %, shown independently by scaling,
  a Monte Carlo regime map and direct simulation (Basilisk, adaptive VOF).
- Width and length of a stain do not determine drop size, speed and angle; adding the stain volume makes the
  inversion unique, with explicit error amplification factors.
- Goal: the first identifiability and uncertainty analysis of bloodstain reconstruction.

<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/blood-drop-spreading-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/blood-drop-spreading-light.png"><img src="assets/blood-drop-spreading-light.png" width="72%" alt="Simulated spreading of a blood drop: Newtonian and shear-thinning models coincide"></picture>
</p>
<p align="center"><sub>Simulated spreading of a 2 mm blood drop at 4 m/s (Basilisk, 256 cells per diameter): Newtonian and shear-thinning blood are indistinguishable; only the zero-shear viscosity bound differs.</sub></p>

---

## Research notes

Each note comes with its own code. All are being revised (English versions, convergence studies, extended
verification).

<p align="center">
<a href="https://github.com/Koussay17/Non-Singular-Cosmological-Bounce-String-Corrections-Duality-Thresholds-and-Global-Dynamics"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/bounce-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/bounce-light.svg"><img src="assets/cards/bounce-dark.svg" width="49%" alt="bounce"></picture></a>
<a href="https://github.com/Koussay17/Vlasov-Poisson-Two-Stream-Instability-Landau-Response-Penrose-Criterion-and-PIC-Verification"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/vlasov-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/vlasov-light.svg"><img src="assets/cards/vlasov-dark.svg" width="49%" alt="vlasov"></picture></a>
<a href="https://github.com/Koussay17/Inviscid-Shear-Flow-Instability-Rayleigh-Theory-Kelvin-Helmholtz-Modes-and-Numerical-Verificatio"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/shear-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/shear-light.svg"><img src="assets/cards/shear-dark.svg" width="49%" alt="shear"></picture></a>
<a href="https://github.com/Koussay17/Symplectic-Integration-Hamiltonian-Modified-Dynamics-Chaos-KAM-and-Long-Time-Accuracy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/symplectic-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/symplectic-light.svg"><img src="assets/cards/symplectic-dark.svg" width="49%" alt="symplectic"></picture></a>
<a href="https://github.com/Koussay17/Fourier-Modal-Diffraction-Li-Factorization-Rules-Convergence-and-Edge-Singularities"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/fourier-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/fourier-light.svg"><img src="assets/cards/fourier-dark.svg" width="49%" alt="fourier"></picture></a>
<a href="https://github.com/Koussay17/Hyperbolic-Conservation-Laws-Weak-Solutions-Shock-Waves-Entropy-and-Compressible-Flow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/conservation-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/conservation-light.svg"><img src="assets/cards/conservation-dark.svg" width="49%" alt="conservation"></picture></a>
<a href="https://github.com/Koussay17/Turbulence-Structure-Functions-Kolmogorov-Four-Fifths-Law-Dissipative-Anomaly-and-Intermittency"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/turbulence-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/turbulence-light.svg"><img src="assets/cards/turbulence-dark.svg" width="49%" alt="turbulence"></picture></a>
<a href="https://github.com/Koussay17/Nonholonomic-Mechanics-Geometric-Constraints-Lie-Brackets-Holonomy-and-Dynamical-Attractors"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/nonholonomic-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/nonholonomic-light.svg"><img src="assets/cards/nonholonomic-dark.svg" width="49%" alt="nonholonomic"></picture></a>
<a href="https://github.com/Koussay17/Boltzmann-to-Navier-Stokes-Chapman-Enskog-Gauss-Hermite-Quadrature-and-Lattice-Boltzmann"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/boltzmann-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/boltzmann-light.svg"><img src="assets/cards/boltzmann-dark.svg" width="49%" alt="boltzmann"></picture></a>
<a href="https://github.com/Koussay17/Viscoelastic-Film-Retraction-Taylor-Culick-Dynamics-Oldroyd-B-Singularity-and-FENE-P-Regularization"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/viscoelastic-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/cards/viscoelastic-light.svg"><img src="assets/cards/viscoelastic-dark.svg" width="49%" alt="viscoelastic"></picture></a>
</p>

---

## Methods and tools

**Analysis** — asymptotics, spectral and operator theory, identifiability and inverse problems, kinetic theory
(Boltzmann, Vlasov), hyperbolic PDEs · **Verification** — SymPy, Mathematica, Lean 4 / Mathlib, interval and ball
arithmetic · **Computation** — first-principles phonon transport (Quantum ESPRESSO, phono3py), Basilisk (VOF,
adaptive meshes), particle-in-cell, lattice Boltzmann, finite volumes, Monte Carlo and Bayesian inference

![Python](https://img.shields.io/badge/Python-2e5d7d?style=for-the-badge&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-2e5d7d?style=for-the-badge&logo=c&logoColor=white)
![LaTeX](https://img.shields.io/badge/LaTeX-2e5d7d?style=for-the-badge&logo=latex&logoColor=white)
![Lean](https://img.shields.io/badge/Lean_4-2e5d7d?style=for-the-badge)
![Basilisk](https://img.shields.io/badge/Basilisk-2e5d7d?style=for-the-badge)
![Linux](https://img.shields.io/badge/Linux-2e5d7d?style=for-the-badge&logo=linux&logoColor=white)

---

<div align="center">

<sub>Koussay Mansouri · <a href="https://orcid.org/0009-0001-1723-3324">ORCID</a> · <a href="mailto:koussay.mansouri@uphf.fr">koussay.mansouri@uphf.fr</a></sub>

</div>
