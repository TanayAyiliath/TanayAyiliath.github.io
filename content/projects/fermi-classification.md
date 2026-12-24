---
title: "Classifying pulsar and blazar candidates in the Fermi-LAT gamma-ray catalog"
subtitle: "DSAI 5103 Intelligent Data Analytics final project, University of Oklahoma · Fall 2026"
description: "Separating pulsars from blazars in the Fermi-LAT 4FGL-DR4 catalog with six models and nested cross-validation, then ranking unassociated sources as pulsar candidates."
blurb: "Can catalog spectral and variability measurements separate gamma-ray pulsars from blazars? Six models, nested cross-validation, and a ranked shortlist of unassociated sources."
when: "Fall 2026"
thumb: "/img/thumbs/fermi.webp"
weight: 1
facts:
  - {k: "Instructor", v: "Dr. Charles Nicholson"}
  - {k: "Role", v: "Sole author: topic, data, analysis, writing and presentation"}
  - {k: "Tools", v: "R (FITSio, ggplot2, glmnet, earth, ranger, xgboost, e1071)"}
  - {k: "Code", v: "[fermi-pulsar-blazar-classification](https://github.com/TanayAyiliath/fermi-pulsar-blazar-classification)"}
---
## Problem

The Fermi Large Area Telescope (LAT) surveys the sky in gamma rays. Its 4FGL-DR4 catalog lists 2,423 sources with no known counterpart at other wavelengths. Follow-up observations take time, so a ranked list of likely pulsars helps decide what to check first.

A pulsar is a spinning neutron star. A blazar is an active galaxy with a jet from its central black hole pointed close to our line of sight. Pulsar gamma-ray spectra usually curve and fall off at high energies, while blazar brightness often changes a lot over time. Spectral shape and variability should therefore help separate the two.

**Research question.** Can catalog spectral and variability measurements separate pulsars from blazars, and do flexible models do clearly better than a linear baseline? A second aim is to turn the best model into a ranked, flagged shortlist of unassociated sources.

## Data

The data is the 4FGL-DR4 catalog (`gll_psc_v35.fit`), 7,195 sources. The labelled set has 320 pulsars and 3,933 blazars, so pulsars make up only 7.5% of it, and a model that calls every source a blazar would be 92.5% accurate and find no pulsars. Sixteen predictors describe spectral shape, brightness, variability and hardness ratios between neighbouring energy bands.

{{< fig src="/img/fermi/fig1_counts.webp" w="1100" h="677" n="1" >}}Number of catalog sources in each group: blazars (negative class), other classes (excluded), pulsars (positive class) and unassociated sources, which are scored only after model selection.{{< /fig >}}

## Class differences

All figures use the same colours: blue for blazars, red for pulsars and grey for unassociated sources. Pulsars tend to have higher curvature than blazars, and their variability index sits at low values.

{{< fig src="/img/fermi/fig2_densities.webp" w="1100" h="846" n="2" >}}Distributions of four predictors for blazars, pulsars and unassociated sources.{{< /fig >}}

Most pulsars sit at high curvature and low variability. But many blazars share this region, so these two variables are not enough on their own.

{{< fig src="/img/fermi/fig3_curv_var.webp" w="1100" h="677" n="3" >}}Curvature against log₁₀ variability index for labelled sources.{{< /fig >}}

The two photon indices are strongly correlated, and flux, energy flux and detection significance move together. This can make logistic regression coefficients unstable, which is one reason to include a penalised model.

{{< fig src="/img/fermi/fig4_correlation.webp" w="1100" h="931" n="4" >}}Correlation matrix of the predictors for labelled sources.{{< /fig >}}

Pulsars cluster near the Galactic plane, while blazars spread more widely. The models do not use position, since it mostly reflects where sources are easy to identify.

{{< fig src="/img/fermi/fig5_latitude.webp" w="1100" h="677" n="5" >}}Absolute Galactic latitude by group.{{< /fig >}}

The first three principal components explain 57.4% of the variance. PC1 loads mainly on flux, significance and variability, PC2 contrasts the photon indices with flux, and PC3 contrasts curvature with variability. Pulsars lie mostly on one side of the PC1 and PC2 plot but overlap with blazars.

{{< fig src="/img/fermi/fig6_pca.webp" w="1100" h="677" n="6" >}}First two principal components of the labelled sources.{{< /fig >}}

## Method

- **Six models,** from a linear baseline to flexible non-linear methods: logistic regression, elastic net, MARS, random forest, XGBoost and a radial-kernel SVM.
- **Leakage control.** Source names, association fields, `SpectrumType`, the `PLEC_*` fit variables and `Pivot_Energy` are removed. Imputation, missing flags, clipping and scaling are learned on the training fold only.
- **Nested validation.** The outer loop is stratified 5-fold cross-validation repeated 3 times (15 test folds). An inner stratified 3-fold CV picks the tuning setting with the highest PR-AUC. The test fold never informs tuning.
- **Metric.** The main metric is the area under the precision-recall curve (PR-AUC), which suits a rare positive class better than accuracy or ROC-AUC alone.
- **Checks.** Robustness reruns without brightness predictors, without uncertain BCU blazars, without flagged sources and with class weights, plus permutation importance, calibration, and a Mahalanobis out-of-distribution flag for unassociated sources.

## Results

All six models rank pulsars far better than random, and they sit within 0.010 PR-AUC of each other, well inside one fold standard deviation. Extra model complexity adds little.

<div class="scroll"><table>
<caption>Mean results over 15 outer test folds after nested tuning (standard deviation in brackets). Recall and precision use a 0.5 cut-off.</caption>
<thead><tr><th>Model</th><th>PR-AUC</th><th>ROC-AUC</th><th>Brier</th><th>Recall</th><th>Precision</th></tr></thead>
<tbody>
<tr><td>Random forest</td><td>0.930 (0.024)</td><td>0.988</td><td>0.017</td><td>0.789</td><td>0.924</td></tr>
<tr><td>XGBoost</td><td>0.927 (0.018)</td><td>0.989</td><td>0.017</td><td>0.803</td><td>0.895</td></tr>
<tr><td>SVM (radial)</td><td>0.927 (0.022)</td><td>0.985</td><td>0.016</td><td>0.818</td><td>0.921</td></tr>
<tr><td>Logistic regression</td><td>0.923 (0.024)</td><td>0.986</td><td>0.017</td><td>0.815</td><td>0.887</td></tr>
<tr><td>Elastic net</td><td>0.922 (0.025)</td><td>0.985</td><td>0.017</td><td>0.804</td><td>0.895</td></tr>
<tr><td>MARS</td><td>0.920 (0.020)</td><td>0.983</td><td>0.017</td><td>0.808</td><td>0.912</td></tr>
</tbody></table></div>

{{< fig src="/img/fermi/fig7_pr.webp" w="1100" h="677" n="7" >}}Precision-recall curves from out-of-fold probabilities averaged over three repeats. The dashed line is the pulsar fraction.{{< /fig >}}

Curvature significance, curvature and fractional variability matter most, in line with the exploration. Dropping the three brightness predictors lowers PR-AUC by only about 0.01, so the models do not lean mainly on which sources are bright enough to identify.

{{< fig src="/img/fermi/fig9_importance.webp" w="1100" h="762" n="8" >}}Permutation importance for random forest: drop in PR-AUC when one predictor is shuffled. Bars show the mean over 5 test folds, error bars one standard deviation.{{< /fig >}}

The lowest and highest probability bins match the observed pulsar fractions well. In the middle range random forest is under-confident, though these bins hold few sources.

{{< fig src="/img/fermi/fig8_calibration.webp" w="1100" h="677" n="9" >}}Calibration of random forest probabilities in ten bins. Point size shows the number of sources.{{< /fig >}}

For follow-up, the useful measure is how many true pulsars sit in the top *N* of the ranked list. The top 25, 50 and 100 labelled sources are all pulsars. A cut-off of 0.217 gives 80% precision and keeps 89% of known pulsars.

{{< fig src="/img/fermi/fig10_capacity.webp" w="1100" h="677" n="10" >}}Precision and recall when following up the top *N* labelled sources by random forest score. The dotted line marks the 0.80 precision cut-off.{{< /fig >}}

Unassociated sources are fainter, less variable and more curved than the labelled set, so cross-validation results may not carry over fully. Of the 2,423, 619 pass the cut-off. Thirty-one of these look unlike the training data and carry a flag, which leaves 588 unflagged candidates, most within 10° of the Galactic plane.

{{< fig src="/img/fermi/fig11_unassoc_scores.webp" w="1100" h="677" n="11" >}}Random forest scores for the 2,423 unassociated sources. Black marks sources with the out-of-distribution flag. The dashed line is the 0.217 cut-off.{{< /fig >}}

## Conclusion

Catalog spectral and variability measurements separate pulsars from blazars well, but flexible models add at most 0.007 PR-AUC over logistic regression. The separation is close to linear in these predictors. The hardest cases are uncertain BCU blazars and faint, weakly curved millisecond pulsars. The ranked list can order pulsation searches, starting with high-scoring, unflagged sources, while the scores remain a guide rather than identifications.
