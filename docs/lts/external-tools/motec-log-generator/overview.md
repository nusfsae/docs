---
title: Overview
parent: MotecLogGenerator
nav_order: 1
permalink: /lts/external-tools/motec-log-generator/overview/
---

# Overview

[MoTecLogGenerator](https://github.com/nusfsae/MotecLogGenerator) is a
utility for generating MoTeC `.ld` files that can be analyzed with
[i2 Pro](https://www.motec.com.au/i2/i2overview/) from external log
sources. Generated log files are "Pro Enabled", so they open in either
*i2 Standard* or *i2 Pro*.

## Supported inputs

- Raw CAN bus logs (paired with a
  [DBC](https://docs.openvehicles.com/en/latest/components/vehicle_dbc/docs/dbc-primer.html)
  file describing the frame structure)
- CSV files
- COBB Accessport logs

## Resampling

All signals from the input log are resampled to a fixed frequency,
because MoTeC expects channels to carry messages at a constant
frequency — which is rarely true of raw logs. Vehicle CAN logs in
particular contain messages that only fire on certain actions. The
resample frequency is configurable (see [Usage]({{ "/lts/external-tools/motec-log-generator/usage/" | relative_url }})).

## In the lts family

Pinned in `lts` as `external/MotecLogGenerator`; the pytest suite builds
replay fixtures with it. Its
[`ldparser`](https://github.com/nusfsae/ldparser) submodule provides the
display-unit writer behavior needed for i2 math-channel binding — see
the [ldparser book]({{ "/lts/external-tools/ldparser/overview/" | relative_url }}).
