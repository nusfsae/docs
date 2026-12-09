---
title: Utilities & telemetry
description: lts.util helpers, PhysicalConstants, and the telemetry classes
parent: API Reference
nav_order: 5
permalink: /lts/api/utilities/
---

# Utilities & telemetry

Source: [`nusfsae/lts-kit`](https://github.com/nusfsae/lts-kit) (mounted at
`src/+lts/+util`) and [`nusfsae/lts` → `src/+lts/+telemetry/`](https://github.com/nusfsae/lts/tree/main/src/+lts/+telemetry).

## `lts.util` functions

| Function | Signature | Purpose |
|---|---|---|
| `clamp` | `value = clamp(value, lo, hi)` | saturate to bounds |
| `saturate` | `value = saturate(value)` | clamp to [-1, 1] |
| `fieldOr` | `value = fieldOr(s, fieldName, defaultValue)` | struct field with fallback |
| `fieldOrDefault` | `value = fieldOrDefault(s, fieldName, defaultValue)` | variant with default-first semantics |
| `loadMatSafe` | `data = loadMatSafe(fileName, caller)` | load `.mat` with plain-data screening (no code execution objects) |
| `maxFinite` / `minFinite` | `value = maxFinite(values)` | finite-only extremes (ignore NaN) |
| `mergeStructRecursive` | `out = mergeStructRecursive(base, overrides)` | deep struct merge (config overrides) |
| `repoRoot` | `root = repoRoot(startPath)` | locate the repository root from any file path |
| `shellJoin` / `shellQuote` | `command = shellQuote(value)` | safe Windows/POSIX shell quoting |
| `validatePythonCommand` | `command = validatePythonCommand(command, caller)` | validate the Python executable used by hybrid pipelines |

Changes to `lts-kit` affect every consumer — integration-lead approval
required (open an issue first).

## `lts.util.PhysicalConstants`

Constant class (gravity, etc.) used instead of literals, so components stay
independent of the caller's assumptions.

## Telemetry classes

| Class | Purpose |
|---|---|
| [`StateLogBuilder`](https://github.com/nusfsae/lts/blob/main/src/+lts/+telemetry/StateLogBuilder.m) (handle) | captures per-step state into the `stateLog` consumed by analysis |
| [`TelemetryExporter`](https://github.com/nusfsae/lts/blob/main/src/+lts/+telemetry/TelemetryExporter.m) | exports MoTeC-style CSV and `.ld` files per run |
| [`GraphPlotter`](https://github.com/nusfsae/lts/blob/main/src/+lts/+telemetry/GraphPlotter.m) | simulation dashboards (`ShowPlots` / `SingleWindow`) |

Telemetry channel names are pinned by
`tests/TelemetryChannelConformanceTest.m` in `lts` and by each component's
`ConformanceTest` — the channel map consumed by correlation lives in
[`config/motec/`](https://github.com/nusfsae/lts/tree/main/config/motec).
