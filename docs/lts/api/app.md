---
title: App entry points
description: run_simulation, run_all, run_correlation, and the governed plant pipeline
parent: API Reference
nav_order: 3
permalink: /lts/api/app/
---

# App entry points

Source: [`nusfsae/lts` → `src/+lts/+app/`](https://github.com/nusfsae/lts/tree/main/src/+lts/+app).
All entry points accept name/value pairs via `inputParser` (all optional,
defaults shown).

## `lts.app.run_simulation`

```matlab
[stateLog, lapTime] = lts.app.run_simulation( ...
    'Track', 'skidpad', 'Car', 'R25', 'dt', 0.001, ...
    'ShowPlots', false, 'ExportMoTeC', true)
```

| Option | Default | Notes |
|---|---|---|
| `Track` | `'skidpad'` | `'straight10' 'straight' 'straight75' 'oval' 'skidpad' 'autocross' 'busstop' 'slalom' '90turn'` or `'2026enduro'` (loads a `.mat`) |
| `Car` | `'R25'` | any function in `src/+lts/+vehicles/<name>.m` |
| `TrackFile` | endurance grid `.mat` | used when `Track = '2026enduro'` |
| `ShowPlots` / `SingleWindow` | `false` | dashboards after the run |
| `ExportMoTeC` | `true` | writes `exports/motec_<track>_<car>_<time>.csv/.ld` |
| `dt` | `0.001` | timestep [s] |

## `lts.app.run_all`

```matlab
results = lts.app.run_all('Cars', {'R25','R26_base'}, 'Tracks', {'skidpad','autocross'}, ...
                          'dt', 0.001, 'ExportMoTeC', true)
```

Batch runner: every car × every track, inlined pipeline (track →
`VehicleManager` → `DriverModel` → `Simulator` → `TelemetryExporter`).

## `lts.app.run_correlation`

```matlab
[stateLog, lapTime, outputs] = lts.app.run_correlation( ...
    'MoTeCFile', 'data/real_run.ld', 'Lap', 4, ...
    'VehicleConfig', @lts.vehicles.R25, 'TuningFile', 'R25_correlation_tuning', ...
    'PowertrainMode', 'motor_torque_command', 'LimitMotorTorqueByPackPower', true, ...
    'Track', '2026enduro')
```

Key options: `MoTeCFile` / `ReplayCsv` (input log or pre-normalized replay),
`Lap`, `LdxFile`, `ChannelMap`, `CorrelationConfig`, `VehicleConfig`,
`VehicleTuning`/`TuningFile`, `Track`, `ReplayDomain` (`'time'`),
`BrakeMode` (`'ratio'`), `PowertrainMode`
(`'throttle'` | `'motor_torque_command'` | `'motor_torque_delivered'`),
`LimitMotorTorqueByPackPower`, `PackPowerAdvanceS`, `MotorTorqueCommandDelayS`,
`Dt`, `TelemetryMode`, `WheelSolveIterations`, `ImportFrequency`.
`run_correlation_segments` runs the same replay in segments.
Guides: [Correlation Replay]({{ "/lts/correlation/replay/" | relative_url }}).

## `lts.app.tune_correlation`

Legacy surrogate replay-fit diagnostic (drives
[`scripts/correlation_surrogate.py`](https://github.com/nusfsae/lts/blob/main/scripts/correlation_surrogate.py)):
`'LegacyDiagnostic', true, 'MoTeCFile', ...`.

## Governed plant pipeline

The calibration → validation → prediction chain (see
[Example workflow]({{ "/lts/workflow-governance/example-workflow/" | relative_url }})
for the full narrative).

### `lts.app.preprocess_plant_data`

```matlab
outputs = lts.app.preprocess_plant_data( ...
    'MoTeCFile', 'data/run.ld', 'LdxFile', 'data/run.ldx', ...
    'ChannelMap', 'config/motec/r25_real_channel_map.json', ...
    'OutputBase', 'exports/plant_data/run')
```

Options: `MoTeCFile`, `Lap`, `LdxFile`, `ChannelMap`, `ImportFrequency`,
`OutputBase`, `PythonCommand`. Produces the replay CSV + extraction report.

### `lts.app.calibrate_plant`

```matlab
output = lts.app.calibrate_plant( ...
    'VehicleConfig', @lts.vehicles.R25, ...
    'Manifest', 'config/governance/r25_parameter_manifest.json', ...
    'DatasetCatalog', 'config/governance/r25_dataset_catalog.json', ...
    'DatasetIds', "r25-coastdown-01", 'Stages', lossStage, ...
    'ArtifactId', 'r25-calibration-v1', 'MaxIterations', 100)
```

Stage structs are consumed by `lts.calibration.StagedCalibrator`; residual
callbacks must evaluate complete experiments (whole-run dataset assignment).

### `lts.app.run_plant_validation`

```matlab
report = lts.app.run_plant_validation( ...
    'ReplayCsv', 'exports/plant_data/run_replay.csv', ...
    'Manifest', '...manifest.json', 'CalibrationArtifact', '...calibration.json', ...
    'Track', '2026enduro', 'Scenario', struct('air_density', 1.18))
```

Options: `ReplayCsv`, `Manifest`, `CalibrationArtifact`, `Track`,
`Scenario`, `Dt`, `PreferGpsKinematics` (default `true`), `GpsSmoothingS`
(default 0.35). One initialization for the whole run.

### `lts.app.predict_design_change`

```matlab
result = lts.app.predict_design_change( ...
    'VehicleConfig', @lts.vehicles.R25, ...
    'Manifest', '...manifest.json', 'CalibrationArtifact', '...calibration.json', ...
    'Change', 'config/design_changes/remove_5kg.json', ...
    'Track', '2026enduro', 'Scenario', struct('air_density', 1.18), ...
    'SampleCount', 10, 'Seed', 25, 'AllowProvisional', true)
```

Options: `VehicleConfig`, `Manifest`, `CalibrationArtifact`, `Change`,
`Track`, `Scenario`, `SampleCount` (0 = deterministic single pair), `Seed`,
`AllowProvisional` (default `false`), `OptimizerOptions`. Returns paired
baseline/variant study (`deltaLapTime`, `uncertainty`, `decisionStatus`).
