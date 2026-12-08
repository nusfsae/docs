---
title: Bootstrap and tests
parent: Getting Started
nav_order: 2
permalink: /lts/getting-started/bootstrap-and-tests/
---

# Bootstrap and tests

## One-command bootstrap (MATLAB)

From anywhere in MATLAB:

```matlab
run('<repo>/scripts/setup.m')
```

Initializes the submodules the tests need (skips the private telemetry
visualizer) and prints the `addpath` lines.

## Manual clone

```bash
git clone https://github.com/nusfsae/lts.git
cd lts
git submodule update --init
```

Components mount at their monorepo paths (`src/+lts/+components/+Aero`,
…).

## Running the test suites

| Suite | Command | Time |
|---|---|---|
| MATLAB audit tests | `addpath('src'); addpath('scripts'); run_audit_tests` | ~2.5 min |
| Python tests | `python -m pytest tests -q` | — |
| Component repos | `cd` into the repo, run `run_tests` | — |

Tire `.tir` files are untracked (licensing); those tests skip. A changed
**golden lap time** is not a failure — it's the subject of the PR.
