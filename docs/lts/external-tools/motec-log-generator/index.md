---
title: MotecLogGenerator
description: Generate MoTeC .ld files from CAN/CSV logs
parent: External Tools
nav_order: 1
has_children: true
has_toc: false
permalink: /lts/external-tools/motec-log-generator/
---

# MotecLogGenerator

Generate MoTeC `.ld` files (openable in i2 Standard or i2 Pro) from CAN
bus or CSV logs.

- Repo: [`nusfsae/MotecLogGenerator`](https://github.com/nusfsae/MotecLogGenerator)
  (fork of [stevendaniluk/MotecLogGenerator](https://github.com/stevendaniluk/MotecLogGenerator))
- In `lts`: the `external/MotecLogGenerator` submodule; the pytest suite
  uses it to build replay fixtures.

| Page | What's inside |
|---|---|
| [Overview]({{ "/lts/external-tools/motec-log-generator/overview/" | relative_url }}) | Inputs, resampling behavior |
| [Usage]({{ "/lts/external-tools/motec-log-generator/usage/" | relative_url }}) | CAN and CSV conversion commands |
