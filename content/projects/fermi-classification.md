---
title: "Machine learning classification of Fermi gamma-ray sources"
date: 2026-11-01
summary: "Separating pulsars from blazars in the Fermi-LAT 4FGL-DR4 catalogue, and flagging 619 new pulsar candidates. DSAI 5103 final project, Fall 2026."
blurb: "Finding new pulsar candidates among unidentified Fermi gamma-ray sources with nested cross-validated machine learning in R."
stat: {value: "0.93", label: "PR-AUC vs 0.075 baseline"}
weight: 1
tags: ["machine learning", "astrophysics", "R", "classification"]
---
**Course:** DSAI 5103 Intelligent Data Analytics, University of Oklahoma (Dr. Charles Nicholson) · **Dates:** Fall 2026 · **Tools:** R, ranger, xgboost, glmnet, e1071, earth

## Question

About a third of the gamma-ray sources that Fermi has detected have no known counterpart. Can a model trained on known pulsars and blazars point to which unassociated sources are likely pulsars?

## Method

- Built an end-to-end R pipeline on the Fermi-LAT 4FGL-DR4 catalogue (320 pulsars, 3,933 blazars, 2,423 unassociated sources), with spectral and variability features, missing-data flags and PCA.
- Compared 6 models (Random Forest, RBF SVM, XGBoost, logistic regression, elastic net, MARS) with nested, repeated cross-validation: outer 5-fold x 3 repeats, inner 3-fold tuning by PR-AUC, since pulsars are only about 7.5% of labelled sources.
- Ran robustness checks (no brightness features, no BCU blazars, no flagged sources, class weights), permutation importance and a missed-pulsar analysis.

## Results

- Random Forest was best: PR-AUC 0.93 against a 0.075 baseline, ROC-AUC 0.99, Brier score 0.017, with well-calibrated probabilities. Its top 100 ranked sources were all true pulsars.
- Scoring the 2,423 unassociated sources with a Mahalanobis out-of-distribution check, 619 passed a precision-0.80 cut-off as new pulsar candidates for follow-up.

Presented in a written report and a 10-minute talk.
