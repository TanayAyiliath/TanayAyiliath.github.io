---
title: "Machine learning for particle track reconstruction"
subtitle: "Graduate research, Department of Physics and Astronomy, University of Oklahoma · May 2026 to present"
description: "Transformer and Mamba models that match detector hits to particle tracks in simulated muon collider events."
blurb: "Transformer and state-space (Mamba) models that group detector hits into particle tracks for a future muon collider, trained on the OSCER supercomputer."
when: "May 2026 to present"
thumb: "/img/thumbs/tracking.webp"
weight: 1
aliases: ["/projects/track-reconstruction/"]
facts:
  - {k: "Advisor", v: "Dr. Jackson Burzynski"}
  - {k: "Role", v: "Graduate Researcher"}
  - {k: "Tools", v: "PyTorch, mamba-ssm, Slurm, OSCER HPC (NVIDIA RTX PRO 6000 Blackwell), Comet ML, pixi"}
tags: ["particle physics", "deep learning", "transformers", "Mamba", "HPC"]
---
## The problem

A particle detector records tens of thousands of hits in each collision. Track reconstruction joins those hits into the curved paths of individual particles. At a future muon collider, background from the beams adds huge numbers of noise hits, which makes the job slow and error-prone for classical methods.

{{< fig src="/img/tracking_toy.webp" w="1212" h="651" >}}The task, shown on a toy event: charged particles curve in a 4 T magnetic field and leave hits on the detector layers, among random noise hits (left). The model must group the hits into tracks (right). Illustration made with simulated toy data, not research results.{{< /fig >}}

## Methods

<figure>
<svg class="diagram" viewBox="0 0 640 120" role="img" aria-label="Pipeline: detector hits go to a hit filter, then an encoder (attention or Mamba), then a mask-attention decoder with Hungarian matching, giving tracks">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" class="ah"/></marker></defs>
<rect class="box" x="5" y="30" width="110" height="56" rx="3"/><text x="60" y="55" text-anchor="middle">Detector hits</text><text class="sub" x="60" y="72" text-anchor="middle">signal + noise</text>
<rect class="box" x="155" y="30" width="110" height="56" rx="3"/><text x="210" y="55" text-anchor="middle">Hit filter</text><text class="sub" x="210" y="72" text-anchor="middle">drops noise</text>
<rect class="box" x="305" y="30" width="130" height="56" rx="3"/><text x="370" y="55" text-anchor="middle">Encoder</text><text class="sub" x="370" y="72" text-anchor="middle">attention or Mamba</text>
<rect class="box" x="475" y="30" width="160" height="56" rx="3"/><text x="555" y="55" text-anchor="middle">Decoder + matching</text><text class="sub" x="555" y="72" text-anchor="middle">hits → tracks</text>
<path class="arr" d="M117 58H151"/><path class="arr" d="M267 58H301"/><path class="arr" d="M437 58H471"/>
</svg>
<figcaption>The two-stage model: a filter removes noise hits, then a MaskFormer-style transformer assigns the remaining hits to tracks.</figcaption>
</figure>

- **Model.** I forked and extended the hepattn MaskFormer transformer. It embeds each hit, encodes the event with attention over hits sorted by angle, and uses a mask-attention decoder with Hungarian matching to assign hits to track candidates.
- **Two-stage pipeline.** A hit filter first removes most noise hits, then the tracker groups the hits that remain. This keeps the expensive step small.
- **Mamba encoder.** I designed and implemented a bidirectional Mamba (state-space model) encoder as a drop-in replacement for the windowed attention encoder, with circular padding for the periodic angle coordinate, and unit-tested it.
- **Controlled comparison.** I set up a fair test of attention against two Mamba variants on frozen code, with several random seeds each and multi-GPU training, so real differences can be told apart from run-to-run noise.
- **Debugging at scale.** On the OSCER supercomputer I traced and fixed multiprocessing and data-loader deadlocks (with gdb), corrupt input values that overflowed 16-bit floats, and NaN values in the matching step, and added stall watchdogs and resume-from-checkpoint.

## Preliminary results

- The attention baseline, re-scored with full metrics on 354 validation events, reached **tracking efficiency 0.932 with a fake rate of 0.033**.
- With the corrupt inputs fixed, the hit filter keeps **99.3% of real hits while rejecting 93.7% of noise**.
- The Mamba encoder trains stably as a drop-in replacement. The controlled comparison with attention is ongoing.

<p class="note">Work in progress with Dr. Burzynski. Results from the latest comparison will be added once they are published.</p>
