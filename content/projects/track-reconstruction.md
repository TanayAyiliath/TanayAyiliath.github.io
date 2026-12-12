---
title: "Machine learning for particle track reconstruction"
date: 2026-05-01
weight: 1
summary: "Transformer and Mamba models that match detector hits to particle tracks in simulated muon collider events. Graduate research with Dr. Jackson Burzynski, May 2026 to present."
tags: ["research", "particle physics", "deep learning", "Mamba", "HPC"]
---
**Role:** Graduate Researcher · **Advisor:** Dr. Jackson Burzynski, Department of Physics and Astronomy, University of Oklahoma · **Dates:** May 2026 to present · **Tools:** PyTorch, mamba-ssm, Slurm, OSCER, Comet ML, pixi

## Problem

A particle detector records tens of thousands of hits per collision event. Track reconstruction groups those hits into the paths of individual particles. At a future muon collider, beam-induced background adds huge numbers of noise hits, which makes this slow and error-prone with classical methods.

## What I did

- Reproduced and extended the hepattn MaskFormer transformer for hit-to-track matching on TrackML-style simulated muon collider data.
- Built a two-tier pipeline: a HitFilter model (4.4M parameters) first removes noise, then the tracker assigns hits to tracks. The filter removed 71% of noise hits (about 56k down to 20k per event), giving tracking efficiency 0.927 and purity 0.951 after 30 epochs on 1,416 training events.
- Designed a bidirectional Mamba encoder (10.07M parameters, 8 layers, dimension 256) as a drop-in replacement for the windowed flash-attention encoder. It scales linearly with the number of hits and uses circular padding for the periodic φ coordinate. On 20,000-hit synthetic events it runs at 0.08 s per forward-backward pass.
- Found and fixed three pipeline failures on the OSCER HPC cluster: a multiprocessing deadlock (traced with gdb), DataLoader fork conflicts on parallel filesystems, and NaN values in Hungarian matching cost matrices. This enabled the first stable 1,000-event training run.

## Next

Benchmark the Mamba encoder against attention on full events, and study accuracy versus speed as hit counts grow.
