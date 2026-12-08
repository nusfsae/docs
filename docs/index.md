---
title: NUS FSAE Documentation
description: One-stop documentation for all NUS FSAE projects
nav_exclude: true
search_exclude: true
has_toc: false
---

# NUS FSAE Documentation

Every department and project gets a **shelf** here. Shelves hold books;
books hold chapters and pages. Shelves can nest.

## Shelves

| Shelf | What's inside |
|---|---|
| [**LTS** — Lap Time Simulator]({{ "/lts/" | relative_url }}) | Transient lap time simulation: getting started, the Main Simulation sub-shelf, MoTeC tooling |

<!-- Future shelves: Firmware, Telemetry, ... -->

## Adding your project

1. Add a shelf folder under `docs/` with an `index.md` landing page —
   the LTS shelf is the pattern to copy.
2. Rule: a page's `parent:` must match its folder, so the sidebar can
   never diverge from the file tree (CI-linted).
3. Open a PR — CI builds the site and checks every link.
