---
title: Vehicle components
description: Aero, Suspension, Chassis, Powertrain, and Tire class reference
parent: API Reference
nav_order: 2
permalink: /lts/api/components/
---

# Vehicle components

Each component lives in its own repository and mounts into `lts` at
`src/+lts/+components/+<Name>`. Every repo ships `validateConfig.m` (pins
the `cfg.<component>` schema) and `tests/ConformanceTest.m` (pins the
interface and telemetry field names) — renaming anything listed below is a
[contract change]({{ "/lts/repos-contracts/contracts/" | relative_url }}).

## Aero — [`nusfsae/lts-aero`](https://github.com/nusfsae/lts-aero)

```matlab
aero = lts.components.Aero.WholeCarAero(xPosition, zPosition, ClA, CdA, pitchSensitivityClA)
mgr  = lts.components.Aero.AeroManager()
mgr  = mgr.addComponent(aeroComponent)            % FrontWing, RearWing, UnderbodyFloor, ...
F_downforce = mgr.computeDownforce(vehicleState)
F_drag      = mgr.computeDrag(vehicleState)
forces      = mgr.computeForces(vehicleState)     % Fz_front, Fz_rear, F_drag, dragHeight, dragXPosition
aero = lts.components.Aero.buildFromConfig(cfg.aero)
```

`computeForces` returns the axle-load struct the Simulator consumes; that
shape is pinned by `tests/ConformanceTest.m`.

## Suspension — [`nusfsae/lts-suspension`](https://github.com/nusfsae/lts-suspension)

```matlab
mgr = lts.components.Suspension.SuspensionManager(vehicleManager, ...)
mgr.warmup(totalMass, ...)
mgr.updateGeometry(steerInput)
loads = mgr.computeCornerLoadsFromChassis(chassis, steer, dt, predictDt)
loads = mgr.initializeCornerLoadsFromChassis(chassis, steer)
[KwF, KwR] = mgr.getAxleRollStiffness()
forces = mgr.getAntiRollBarForces()
frac   = mgr.deriveFrontRollStiffnessFraction()
```

Corner units (`SimpleSuspension`) handle spring/damper/bump-stop per corner
(`computeTireNormalForce`, `computeDamperForce`, `getEffectiveMotionRatio`).
[`AntiRollBar`](https://github.com/nusfsae/lts-suspension) exposes a
capability-based integration bound: `getMaxIntegrationStep()` bounds the
anti-phase mode including the bar coupling `2*B`; callers subcycle the
chassis/suspension loop at that bound. Bar differential wheel rate is
`B = stiffness * motionRatio^2 / leverArm^2`. Per-corner telemetry fields
(`damperPos_FL`, `Fz_FL`, …) are pinned by `ConformanceTest`.

## Chassis — [`nusfsae/lts-chassis`](https://github.com/nusfsae/lts-chassis)

```matlab
chassis = lts.components.Chassis.SimpleChassis(vehicleManager, sprungMass, pitchInertia, rollInertia)
chassis = chassis.setSuspension(suspension)       % structural link, probed by duck typing
chassis.torsionalRigidity = value                 % settable property
chassis.updateFromAccelerations(ax, ay, aeroForces, dt, yawAccel)
k = chassis.computeCornerKinematics()
chassis.getHeave(); chassis.getPitchAngle(); chassis.getRollAngle(); chassis.getRollRate()
```

`cgHeight` is the whole-vehicle CG height; the sprung height is recovered
via `m_s*h_s = m_total*h_total - m_u*h_hub`. Unsprung lateral transfer is
per-axle and never uses the spring/ARB split. `ChassisState` property names
feeding attitude telemetry are pinned.

## Powertrain — [`nusfsae/lts-powertrain`](https://github.com/nusfsae/lts-powertrain)

```matlab
pt = lts.components.Powertrain.EMRAX228Powertrain(matFilePath, drivetrainEfficiency, motorRotorInertia)
pt = pt.setFinalDriveRatio(ratio)
pt = pt.setDrivenWheelRadius(radius)
wheelTorque = pt.computeDriveTorque(speed, throttle)
F_drive     = pt.computeMaxDriveForce(speed)
pedal       = pt.pedalForTorqueFraction(fraction)
pt.updateStateFromDrivenWheels(drivenWheelAngularVelocity)
pt.updateStateFromVehicleSpeed(vehicleSpeed)
maxOmega = pt.getMaxDrivenWheelAngularVelocity()
F        = pt.lookupTractiveForceByRPM(motorRPM)
pt.rpmLimitRPM = 6500;   % hard motor RPM cap (settable)
```

Tractive force comes from the `.mat` motor map (loaded via
`lts.util.loadMatSafe`) with constant-power rolloff after the map endpoint.
Differentials: `OpenDifferential`, `LockedDifferential`, `ClutchLSDDifferential`,
`DrexlerRampPlateDifferential` — all subclasses of the abstract
`DifferentialComponent`.

## Tire — `lts.components.Tire` (in `lts`)

```matlab
tire = lts.components.Tire.PacejkaTire(tirFilePath, varargin)
tire.updateCorner(cornerState, normalLoad, slipAngle, ...)
Fy = tire.computeLateralForce(normalLoad, slipAngle)
Fx = tire.computeLongitudinalForce(normalLoad, slipRatio)
peakMu = tire.getPeakFriction(normalLoad)
kappa  = tire.computeSlipRatioFromKinematics(cornerState, longitudinalSpeed)
tire.updateWheelDynamics(cornerState, driveTorque, brakeTorque, dt, inertia, longitudinalSpeed)
```

Pacejka Magic-Formula evaluation via [MFeval](https://github.com/nusfsae/lts)
(`third-party/mfeval`). `.tir` files are untracked (TTC licensing) — see
[the tire data README](https://github.com/nusfsae/lts/blob/main/src/+lts/+components/+Tire/README.md).
`TireModel` is the abstract base; `TireState` (handle) carries per-corner
state. `TireConstants` holds shared tire constants.
