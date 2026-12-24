---
title: "Accretion rate evolution in young stellar objects"
subtitle: "Undergraduate capstone research, University of Oklahoma · January to December 2025"
description: "An empirical triple power-law model of how mass accretion onto T Tauri stars changes with age and mass, with bootstrap uncertainties and a synthetic population."
blurb: "An empirical triple power-law model of how accretion onto young Sun-like stars falls with age and rises with mass, with bootstrap and Monte Carlo checks."
when: "2025"
thumb: "/img/thumbs/accretion.webp"
weight: 2
aliases: ["/projects/accretion-rates/"]
facts:
  - {k: "Advisors", v: "Dr. Sean Matt, Dr. Javier Serna Quiñones"}
  - {k: "Output", v: "Capstone paper (15 pages) and symposium talk"}
  - {k: "Tools", v: "Python, LMFIT, NumPy, SciPy, Matplotlib"}
  - {k: "Code", v: "[stellar-accretion-analysis](https://github.com/TanayAyiliath/stellar-accretion-analysis)"}
---
## Background and aim

The evolution of mass accretion rates in young stellar objects is a fundamental building block towards understanding the growth and development of low-mass stars. This research investigates the empirical relationship between mass accretion rate (Ṁ), stellar mass (M★) and stellar age (*t*) in T Tauri stars using an empirical triple power-law (ABC) model.

## Data

The compiled dataset holds 1,217 low-mass young stellar objects from the Venuti et al. (2024) and Serna et al. (2021) catalogues. The fit uses the 578 stars with measured accretion rates and masses of up to 2 solar masses.

Each variable on its own explains little: accretion falls weakly with age and rises with mass.

{{< fig src="/img/accretion/a1_trends.webp" w="1100" h="488" n="1" >}}Mass accretion rate against stellar age (left) and stellar mass (right) for stars of up to 2 M☉, with simple linear fits.{{< /fig >}}

## Triple power-law fit

A multivariable fit with LMFIT gives a quantitative scaling between accretion rate, age and mass:

<p class="eq">log Ṁ = (−0.411 ± 0.047) log t + (1.137 ± 0.111) log M★ + (−5.623 ± 0.311)</p>

or equivalently Ṁ = 2.383 × 10⁻⁶ t<sup>−0.411</sup> M★<sup>1.137</sup>, with Ṁ in solar masses per year, *t* in years and M★ in solar masses. Accretion strongly declines with age and increases with stellar mass, as expected.

{{< fig src="/img/accretion/a2_fit.webp" w="1100" h="834" n="2" >}}Mass accretion rate against age for stars of up to 2 M☉, coloured by stellar mass. Lines show the fitted power law at the 10th, 25th, 50th, 75th and 90th mass percentiles, with a rolling median.{{< /fig >}}

## Intrinsic scatter

Each star has its own amplitude *c*, the part of its accretion rate that age and mass do not explain. These values follow a Gaussian with standard deviation 0.541 dex and show no trend with age. This scatter quantifies the stochastic nature of accretion that the power law does not capture: episodic accretion bursts, variable disk conditions, binarity and turbulent viscosity.

{{< fig src="/img/accretion/a3_scatter.webp" w="1100" h="441" n="3" >}}Distribution of individual *c* values with a Gaussian fit, μ = −5.623 and σ = 0.541 (left), and *c* against age coloured by stellar mass (right).{{< /fig >}}

## Uncertainties

Bootstrap resampling and residual analysis with LMFIT constrain the uncertainty on each coefficient, and show how the uncertainty carries through to the predicted accretion rate of individual stars.

{{< fig src="/img/accretion/a4_bootstrap.webp" w="1100" h="735" n="4" >}}Bootstrap and simulated distributions of the age exponent *a*, mass exponent *b* and amplitude *c* (top), predicted accretion rates for two example stars, and correlations between the simulated parameters (bottom).{{< /fig >}}

{{< fig src="/img/accretion/a5_c_simulation.webp" w="1100" h="515" n="5" >}}Actual and simulated distributions of *c* (left), and simulated accretion rates for three example stars against their measured values (right).{{< /fig >}}

## Synthetic population

The fitted model then generates a synthetic cluster of young stars, first with fixed parameters and then with parameters drawn from their fitted normal distributions. Refitting the synthetic data recovers the input parameters, which validates the method.

{{< fig src="/img/accretion/a6_synthetic_fixed.webp" w="1100" h="836" n="6" >}}Synthetic cluster of 578 stars generated with the fitted parameters, with the triple power-law fit at five mass percentiles.{{< /fig >}}

{{< fig src="/img/accretion/a7_synthetic_normal.webp" w="1100" h="837" n="7" >}}Synthetic data with normally distributed parameters, a ~ N(−0.410, 0.049), b ~ N(1.137, 0.108) and c ~ N(−5.623, 0.541).{{< /fig >}}

{{< fig src="/img/accretion/a8_synthetic_vs_real.webp" w="1100" h="731" n="8" >}}Real against synthetic distributions of age, mass and accretion rate (top), and the recovered *a*, *b* and *c* values (bottom).{{< /fig >}}

{{< fig src="/img/accretion/a9_normal_comparison.webp" w="1100" h="730" n="9" >}}Original against synthetic data with normally distributed parameters: distributions and accretion rate against age and mass.{{< /fig >}}

## Output

"Tracing Mass Accretion Histories: An Empirical Analysis of Accretion Rate Evolution in Young Stellar Objects" (December 2025, unpublished), presented at the OU undergraduate capstone research symposium.
