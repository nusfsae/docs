---
title: Governance & validation
description: GovernedVehicle, manifests, artifacts, CertificationGate, PlantValidator
parent: API Reference
nav_order: 4
permalink: /lts/api/governance/
---

# Governance & validation

Source: [`nusfsae/lts` → `src/+lts/+governance/`, `+validation/`, `+calibration/`](https://github.com/nusfsae/lts/tree/main/src/+lts).
Concepts and process: [Governed Prediction]({{ "/lts/workflow-governance/governed-prediction/" | relative_url }}).

## `lts.governance.GovernedVehicle`

```matlab
governed = lts.governance.GovernedVehicle.build(base, manifest, artifact, varargin)
% base:      vehicle-config function handle or VehicleConfig
% manifest:  path/struct — lts.governance.ParameterManifest
% artifact:  path/struct — lts.governance.CalibrationArtifact
% 'Scenario', struct('air_density', 1.18)
```

Pairs a vehicle configuration with its parameter manifest and calibration
artifact; the resulting object builds calibration-honoring vehicles for the
plant pipeline. Parameter roles pinned by the manifest: `design`,
`fixed_measured`, `global_calibrated` (only these may be fitted),
`run_nuisance`, `legacy_effective`.

## Manifests, artifacts, catalogs

| Class | Role |
|---|---|
| [`ParameterManifest`](https://github.com/nusfsae/lts/blob/main/src/+lts/+governance/ParameterManifest.m) | Every parameter: name, units, provenance, uncertainty, role, valid range |
| [`CalibrationArtifact`](https://github.com/nusfsae/lts/blob/main/src/+lts/+governance/CalibrationArtifact.m) | Current best estimates for `global_calibrated` parameters; `certification` state (`provisional` → `baseline-validated` → `transport-validated`) |
| [`DatasetCatalog`](https://github.com/nusfsae/lts/blob/main/src/+lts/+governance/DatasetCatalog.m) | Whole-run datasets with role (`calibration`, `baseline-validation`, `transport-validation`), conditions, SHA-256 |

Schemas are versioned (`lts.governance.calibration-artifact.v1`,
`lts.prediction.design-change.v1`); examples live in
[Example workflow]({{ "/lts/workflow-governance/example-workflow/" | relative_url }}).

## `lts.validation.CertificationGate`

```matlab
gate = lts.validation.CertificationGate.assess(catalog, baselineResults, transportResults, varargin)
```

Pass targets: absolute laptime error ≤ 2%; correct delta direction; change
error ≤ max(20% of measured change, 0.2 s); no recalibration of the changed
car (`variantRefitted == false`).

## `lts.validation.PlantValidator`

```matlab
report = lts.validation.PlantValidator.validate(profile, governed, track, varargin)
metrics = PlantValidator.metrics(stateLog, profile, uncertainty)
trends  = PlantValidator.residualTrends(stateLog, profile, threshold)
balance = PlantValidator.energyBalance(stateLog, profile, mass)
```

Checks position/speed/yaw/wheel-speed error trends, energy balance, and
initialization counts (`initializationCount == 1`, `stateResetCount == 0`).

## Calibration machinery

- `lts.calibration.StagedCalibrator` — runs `calibrate_plant`'s stage
  structs: fitting is allowed only for manifest-permitted parameters,
  tests must be sensitive to them, near-collinear parameters are rejected,
  fitted values must stay in range.
- `lts.prediction.DesignChange` / `DesignStudy` — parse the design-change
  JSON (mass deltas with CG location, aero maps with connected effects) and
  hold the paired baseline/variant study results
  (`HierarchicalOptimizer` samples the uncertainty space).
