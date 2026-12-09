---
title: Components
description: The vehicle component packages
parent: Main Simulation
nav_order: 6
has_children: true
has_toc: false
permalink: /lts/main-simulation/components/
---

# Components

The vehicle model is split across department-owned repos, mounted in
`lts` at their monorepo paths. Each ships `validateConfig` + a
`ConformanceTest` pinning its cfg schema, interface, and telemetry
fields; `VehicleManager.fromConfig` calls all four validators.

| Component | Repository | Mounts at |
|---|---|---|
| [Aero]({{ "/lts/main-simulation/components/aero/" | relative_url }}) | [`nusfsae/lts-aero`](https://github.com/nusfsae/lts-aero) | `src/+lts/+components/+Aero` |
| [Suspension]({{ "/lts/main-simulation/components/suspension/" | relative_url }}) | [`nusfsae/lts-suspension`](https://github.com/nusfsae/lts-suspension) | `src/+lts/+components/+Suspension` |
| [Powertrain]({{ "/lts/main-simulation/components/powertrain/" | relative_url }}) | [`nusfsae/lts-powertrain`](https://github.com/nusfsae/lts-powertrain) | `src/+lts/+components/+Powertrain` |
| [Chassis]({{ "/lts/main-simulation/components/chassis/" | relative_url }}) | [`nusfsae/lts-chassis`](https://github.com/nusfsae/lts-chassis) | `src/+lts/+components/+Chassis` |
| [Kit]({{ "/lts/main-simulation/components/kit/" | relative_url }}) | [`nusfsae/lts-kit`](https://github.com/nusfsae/lts-kit) | `src/+lts/+util` (and `kit/` inside each component) |

Contract changes: paired component + main PRs, integration-lead
approved. Class-level signatures: [API Reference — Vehicle
components]({{ "/lts/api/components/" | relative_url }}).
