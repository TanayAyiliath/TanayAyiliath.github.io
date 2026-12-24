---
title: "Accretion rate evolution in young stars"
subtitle: "Undergraduate capstone research, University of Oklahoma · January to December 2025"
description: "An empirical model of how mass accretion onto 1,217 T Tauri stars changes with age and mass."
blurb: "How fast young Sun-like stars stop feeding on their disks: an empirical model of 1,217 T Tauri stars with bootstrap and Monte Carlo checks."
stat: {value: "1,217", label: "young stars modelled"}
weight: 2
aliases: ["/projects/accretion-rates/"]
facts:
  - {k: "Advisors", v: "Dr. Sean Matt, Dr. Javier Serna Quiñones"}
  - {k: "Output", v: "15-page paper and symposium talk"}
  - {k: "Tools", v: "Python, lmfit, NumPy, SciPy, Matplotlib"}
  - {k: "Code", v: "[TanayAyiliath/stellar-accretion-analysis](https://github.com/TanayAyiliath/stellar-accretion-analysis)"}
tags: ["astrophysics", "star formation", "statistics", "Python"]
---
## Question

Young Sun-like stars (T Tauri stars) grow by pulling gas from the disk around them. How fast does this accretion rate fall as a star ages, and how does it depend on the star's mass?

## Data and method

- Compiled a catalogue of 1,217 low-mass young stars from the Venuti et al. (2024) and Serna et al. (2021) surveys.
- Fit an empirical power-law model with lmfit for stars up to 2 solar masses:

<p class="eq">log Ṁ = (−0.411 ± 0.047) log t + (1.137 ± 0.111) log M★ − (5.623 ± 0.311)</p>

- Checked the uncertainties with 500-sample bootstrap resampling and residual analysis, and tested the residuals with Gaussian fits and Kolmogorov-Smirnov tests.
- Built a Monte Carlo synthetic population of young stars from the fitted model.

## Result

<figure>
<img src="/img/accretion_fit.webp" width="1392" height="552" loading="lazy" decoding="async" alt="Left: accretion rate against stellar age for 578 young stars, coloured by mass, with model lines for 0.3 and 1 solar mass falling with age. Right: histogram of residuals with a Gaussian curve of width 0.541 dex.">
<figcaption>(a) Accretion rate against age for the 578 accreting stars of up to 2 solar masses in the compiled sample, coloured by stellar mass, with the fitted model for two masses. (b) Residuals about the model, with a Gaussian of σ = 0.541 dex. Data and code: <a href="https://github.com/TanayAyiliath/stellar-accretion-analysis">stellar-accretion-analysis</a>.</figcaption>
</figure>

Accretion falls with age and rises with stellar mass, as theory predicts. The leftover scatter is Gaussian with σ = 0.541 dex, which points to episodic accretion, disk conditions, binary companions and turbulence.

## Output

"Tracing Mass Accretion Histories: An Empirical Analysis of Accretion Rate Evolution in Young Stellar Objects" (15 pages, December 2025, unpublished), presented at the OU undergraduate capstone research symposium.
