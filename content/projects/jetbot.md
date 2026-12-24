---
title: "Autonomous JetBot road following with CNN transfer learning"
date: 2026-05-01
summary: "CNN transfer learning that steers a small robot around a track from its camera. Artificial Intelligence course project, team of 2, spring 2026."
blurb: "A small robot that steers itself round a track from its camera, using CNN transfer learning and TensorRT."
when: "Spring 2026"
weight: 2
tags: ["machine learning", "computer vision", "PyTorch", "robotics"]
---
**Course:** Artificial Intelligence, University of Oklahoma (team of 2) · **Dates:** January to May 2026 · **Tools:** PyTorch, TensorRT, PIL, NVIDIA JetBot · [Repository](https://github.com/AI2026-final-project-submission/Team_2)

## What we did

- Collected and hand-labelled a 494-image dataset of steering targets from the JetBot camera in three phases, adding off-centre and recovery views so the robot could correct itself.
- Trained ResNet18, MobileNetV2 and AlexNet (ImageNet-pretrained) as 2-output regressors in PyTorch (MSE loss, Adam, 30 epochs), then optimised them with TensorRT for live inference on the robot.

## Results

ResNet18 gave the lowest validation loss and the most stable laps. MobileNetV2 was lighter but less reliable, and AlexNet served as a baseline. The work is written up in a 22-page report with demo videos.
