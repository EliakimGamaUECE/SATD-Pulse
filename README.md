# SATD Pulse Dataset

A temporally enriched dataset for research on **Self-Admitted Technical Debt (SATD)** in software projects.

This repository provides a consolidated dataset created as part of a **doctoral thesis in Computer Science / Software Engineering**, with the goal of supporting empirical studies on SATD under a **chronological perspective**. The dataset integrates instances from widely used SATD datasets and adds temporal metadata recovered from the version history of the corresponding Git repositories.

## Motivation

Public SATD datasets are commonly used for classification tasks, but they usually provide only the basic fields required for prediction, such as project identifier, comment text, and class label. In general, they do **not** provide standardized temporal metadata indicating when a given comment was introduced into the source code.

This repository addresses that limitation by making available a dataset in which each valid instance is associated with a temporal reference derived from Git history. This enables studies involving:

- chronological train/test splits;
- temporal generalization analysis;
- historical evolution of SATD;
- comparison between chronological and random data partitioning strategies;
- reproducible experiments using temporally ordered instances.

## Repository Structure

```text
.
├── dataset_SATD_Pulse.csv
├── estatistic.py
└── README.md