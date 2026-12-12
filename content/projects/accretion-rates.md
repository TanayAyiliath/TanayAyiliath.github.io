---
title: "Accretion rate evolution in young stellar objects"
date: 2025-12-01
weight: 2
summary: "An empirical model of how mass accretion onto 1,217 T Tauri stars changes with age and mass. Undergraduate capstone with Dr. Sean Matt and Dr. Javier Serna Quiñones, 2025."
tags: ["research", "astrophysics", "statistics", "Python"]
---
**Role:** Undergraduate Researcher (capstone) · **Advisors:** Dr. Sean Matt, Dr. Javier Serna Quiñones, University of Oklahoma · **Dates:** January to December 2025 · **Tools:** Python, lmfit, NumPy, SciPy, Matplotlib

## Question

Young, Sun-like stars (T Tauri stars) grow by pulling gas from the disk around them. How fast does this mass accretion rate fall as a star ages, and how does it depend on the star's mass?

## Data and method

- Compiled a catalogue of 1,217 low-mass young stellar objects from the Venuti et al. (2024) and Serna et al. (2021) surveys.
- Fit an empirical power-law model with lmfit for stars up to 2 solar masses:

  log Ṁ = (−0.411 ± 0.047) log t + (1.137 ± 0.111) log M★ − (5.623 ± 0.311)

- Checked parameter uncertainties with 500-sample bootstrap resampling and residual analysis, and tested the residual distribution with Gaussian fits and Kolmogorov-Smirnov tests.
- Built a Monte Carlo synthetic population of young stars from the fitted model.

## Results

Accretion falls with age and rises with stellar mass, as theory predicts. The remaining scatter is Gaussian with σ = 0.541 dex, which points to episodic accretion, disk conditions, binarity and turbulent viscosity.

## Output

A 15-page paper, "Tracing Mass Accretion Histories: An Empirical Analysis of Accretion Rate Evolution in Young Stellar Objects" (December 2025, unpublished), and a talk at the OU undergraduate capstone research symposium.
