---
title: Simulation core
description: VehicleManager, VehicleConfig, Simulator, VehicleState, DriverModel, tracks
parent: API Reference
nav_order: 1
permalink: /lts/api/simulation-core/
---

# Simulation core

Source: [`nusfsae/lts` → `src/+lts/+simulation/`, `+vehicle/`, `+driver/`, `+components/`](https://github.com/nusfsae/lts/tree/main/src/+lts).

## `lts.vehicle.VehicleManager`

[`VehicleManager.m`](https://github.com/nusfsae/lts/blob/main/src/+lts/+vehicle/VehicleManager.m) — container that wires one vehicle from its components.

```matlab
vm = lts.vehicle.VehicleManager(aero, suspension, powertrain, tire, track, chassis, differential)
vehicle = lts.vehicle.VehicleManager.fromConfig(config, track, dt)   % static
```

- `fromConfig` builds each component from the `VehicleConfig` fields and
  validates the result — this is the only supported wiring path.
- Holds the component handles and vehicle parameters the `Simulator` reads.

## `lts.vehicle.VehicleConfig`

Value class defining the vehicle (~80 fields: mass, geometry, springs,
dampers, ARBs, aero, powertrain, tires, brakes). Concrete cars are
functions in [`src/+lts/+vehicles/`](https://github.com/nusfsae/lts/tree/main/src/+lts/+vehicles)
(`R25`, `R26_base`, `baseline`, …) that return a populated `VehicleConfig`.
Generate a starting file from a spec sheet with
[`scripts/generate_vehicle.py`](https://github.com/nusfsae/lts/blob/main/scripts/generate_vehicle.py)
(see [Setup: the initial car model]({{ "/lts/getting-started/setup/" | relative_url }})).

## `lts.simulation.Simulator`

[`Simulator.m`](https://github.com/nusfsae/lts/blob/main/src/+lts/+simulation/Simulator.m) (handle) — owns the force-first physics loop.

```matlab
sim = lts.simulation.Simulator(vehicleManager, driverModel, dt)
[newState, forces] = sim.step(state, input, ref)         % one control step (subcycles internally)
[newState, forces] = sim.advanceStep(state, input, ref, dt)   % one force-first physics step
```

- `step` subcycles the coupled vehicle so suspension and chassis exchange
  reactions at every physical step.
- An attitude predictor (on by default) extrapolates chassis attitude one
  timestep ahead before suspension corner loads are computed.
- Wheel/contact iterations: semi-implicit fixed-point solve on wheel speed;
  `nWheelIter` iterations each restart from step-start ω.

## `lts.simulation.VehicleState`

[`VehicleState.m`](https://github.com/nusfsae/lts/blob/main/src/+lts/+simulation/VehicleState.m) — dynamic state: speed, position, acceleration, heading, yaw rate, pitch, elapsed time.

```matlab
state = lts.simulation.VehicleState(varargin)
state = state.updateFromPlanarDynamics(ax, ay, yawAccel, ...)
state = state.updateAttitude()
```

## `lts.driver.DriverModel`

[`DriverModel.m`](https://github.com/nusfsae/lts/blob/main/src/+lts/+driver/DriverModel.m) (handle) — look-ahead driver.

```matlab
driver = lts.driver.DriverModel(vehicleManager)
driver = driver.prepareForSimulation(initialState, trackData, dt)
input = driver.computeInput(state, observation)
[throttle, brake, steer] = driver.computeInputs(state)
input = driver.correctPlannedInput(plannedInput, state, ref)
```

Private path applies drive-slip limits, pedal slew, and switch dwell.

## Tracks: `TestTrack`, `WaypointTrack`, `Track`

```matlab
track = lts.components.TestTrack(trackType)
% trackType: 'straight10' 'straight' 'straight75' 'oval' 'skidpad'
%            'autocross' 'busstop' 'slalom' '90turn'  ('2026enduro' loads a .mat)
closed  = track.isClosedLoop()
laps    = track.getWarmupLaps()       % e.g. skidpad warms up before recording
laps    = track.getRecordedLaps()
```

[`WaypointTrack.m`](https://github.com/nusfsae/lts/blob/main/src/+lts/+components/WaypointTrack.m) (base of `TestTrack`) exposes the geometry the driver and correlation replay consume:
`getTrackPoints`, `getCurvature`, `getSurfaceFriction`, `getTotalLength`,
`getHeading`, `getTrackWidth`, `getTrackSideWidths`.
