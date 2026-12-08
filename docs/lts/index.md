---
title: LTS
description: Transient lap time simulation for FSAE vehicles
nav_order: 1
has_children: true
has_toc: false
permalink: /lts/
---

# LTS — Lap Time Simulator

Object-oriented MATLAB simulation for transient FSAE lap times.
[`nusfsae/lts`](https://github.com/nusfsae/lts) integrates the family;
each component (aero, suspension, powertrain, chassis) and the shared
kit live in their own repos, mounted as submodules.

The primary output is a **transportable prediction**: the lap-time
change caused by a physical modification — not just a close replay fit.

## Books

| Book | What's inside |
|---|---|
| [Getting Started]({{ "/lts/getting-started/" | relative_url }}) | Set up the initial car model, run the tests, tracks |
| [Main Simulation]({{ "/lts/main-simulation/" | relative_url }}) | Sub-shelf: architecture, loop, physics, data ingestion, components |
| [Workflow & Governance]({{ "/lts/workflow-governance/" | relative_url }}) | Calibrate-once method, governed prediction, decision log |
| [Repositories & Contracts]({{ "/lts/repos-contracts/" | relative_url }}) | Family & sync, contracts, contributing |
| [Correlation & Data]({{ "/lts/correlation/" | relative_url }}) | MoTeC replay |

Design principles: swappable components behind classes, state objects
that persist across timesteps, data-backed models (EMRAX `.mat`, Pacejka
`.tir`), and focused `stateLog` telemetry.

Branch model, contract process, and CI rules: see
[Repositories & Contracts]({{ "/lts/repos-contracts/" | relative_url }}).

---

## External Tools

> Third-party MoTeC tooling on its own shelf — consumed as-is: changes
> land upstream or in our forks, never in `lts`.

| Book | What's inside |
|---|---|
| [MotecLogGenerator]({{ "/lts/external-tools/motec-log-generator/" | relative_url }}) | Generate `.ld` files from CAN/CSV logs |
| [ldparser]({{ "/lts/external-tools/ldparser/" | relative_url }}) | Parse and write `.ld` telemetry files |
