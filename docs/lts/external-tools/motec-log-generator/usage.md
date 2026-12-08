---
title: Usage
parent: MotecLogGenerator
nav_order: 2
permalink: /lts/external-tools/motec-log-generator/usage/
---

# Usage

Sample log files: the
[repo's](https://github.com/nusfsae/MotecLogGenerator) `examples/`
directory.

## CAN bus logs

```bash
python3 motec_log_generator.py /path/to/my/data/can_data.log CAN --dbc /path/to/my/data/car.dbc
```

Generates `can_data.ld`. The CAN log must be paired with a DBC file
describing the structure of the frames.

## CSV logs

```bash
python3 motec_log_generator.py /path/to/my/data/csv_data.csv CSV
```

Generates `csv_data.ld`.

**The first column of the CSV file must be time.** CSV headers can
include units using `Channel Name (unit)`, for example
`Engine RPM (rpm)`. Supported units are written using MoTeC-compatible
display-unit bytes derived from a known-good MoTeC log; channels
without a unit suffix are exported as unitless.
