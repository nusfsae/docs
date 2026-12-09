---
title: LTS
description: Transient lap time simulation for FSAE vehicles
nav_order: 1
has_children: true
has_toc: false
permalink: /lts/
---

# LTS

## Books

| Book | What's inside |
|---|---|
| [Getting Started]({{ "/lts/getting-started/" | relative_url }}) | Set up the initial car model, run the tests, tracks |
| [Main Simulation]({{ "/lts/main-simulation/" | relative_url }}) | Sub-shelf: architecture, loop, physics, data ingestion, components |
| [Workflow & Governance]({{ "/lts/workflow-governance/" | relative_url }}) | Calibrate-once method, governed prediction, decision log |
| [Repositories & Contracts]({{ "/lts/repos-contracts/" | relative_url }}) | Family & sync, contracts, contributing |
| [Correlation & Data]({{ "/lts/correlation/" | relative_url }}) | MoTeC replay |
| [API Reference]({{ "/lts/api/" | relative_url }}) | Class- and function-level reference (draft) |


---

## External Tools

> Third-party MoTeC tooling on its own shelf — consumed as-is: changes
> land upstream or in our forks, never in `lts`.

| Book | What's inside |
|---|---|
| [MotecLogGenerator]({{ "/lts/external-tools/motec-log-generator/" | relative_url }}) | Generate `.ld` files from CAN/CSV logs |
| [ldparser]({{ "/lts/external-tools/ldparser/" | relative_url }}) | Parse and write `.ld` telemetry files |
