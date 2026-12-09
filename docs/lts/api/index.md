---
title: API Reference
description: Class- and function-level reference for the lts MATLAB code
parent: LTS
nav_order: 7
has_children: true
has_toc: false
permalink: /lts/api/
---

# API Reference

> **Draft** — signatures extracted from source on 2026-12-09. Coverage is
> partial (the core surface only); always verify against the linked source
> file. Component interfaces are pinned by each repo's `ConformanceTest`,
> so what is documented here cannot drift silently.

| Page | What's inside |
|---|---|
| [Simulation core]({{ "/lts/api/simulation-core/" | relative_url }}) | `VehicleManager`, `VehicleConfig`, `Simulator`, `VehicleState`, `DriverModel`, tracks |
| [Vehicle components]({{ "/lts/api/components/" | relative_url }}) | Aero, Suspension, Chassis, Powertrain, Tire classes and their contracts |
| [App entry points]({{ "/lts/api/app/" | relative_url }}) | `run_simulation`, `run_all`, `run_correlation`, the governed plant pipeline |
| [Governance & validation]({{ "/lts/api/governance/" | relative_url }}) | `GovernedVehicle`, manifests, artifacts, `CertificationGate`, `PlantValidator` |
| [Utilities & telemetry]({{ "/lts/api/utilities/" | relative_url }}) | `lts.util` helpers, `PhysicalConstants`, telemetry classes |

Class names map to folders: `lts.<package>.<Class>` lives in
`src/+lts/+<package>/` here, or in the component repository mounted there.
