---
title: ldparser
description: Parse and write MoTeC .ld telemetry files
parent: External Tools
nav_order: 2
has_children: true
has_toc: false
permalink: /lts/external-tools/ldparser/
---

# ldparser

Parse (and, in the NUS fork, write) MoTeC `.ld` telemetry files.

- Repo: [`nusfsae/ldparser`](https://github.com/nusfsae/ldparser)
  (fork of [gotzl/ldparser](https://github.com/gotzl/ldparser))
- In `MotecLogGenerator` as its `ldparser` submodule — its writer
  behavior makes generated `.ld` files work with i2 math channels and
  Data Properties.

| Page | What's inside |
|---|---|
| [Overview]({{ "/lts/external-tools/ldparser/overview/" | relative_url }}) | Parser origins, the fork's reverse-engineered writer notes |
| [Usage]({{ "/lts/external-tools/ldparser/usage/" | relative_url }}) | Command-line usage, lap extraction |
