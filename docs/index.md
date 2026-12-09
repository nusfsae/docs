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

| Shelf | Content |
|---|---|
| [**LTS** — Lap Time Simulator]({{ "/lts/" | relative_url }}) | LTS Department |


<!-- Future shelves: Firmware, Telemetry, ... -->

## Adding your project

1. Add a shelf folder under `docs/` with an `index.md` landing page —
   the LTS shelf is the pattern to copy.
2. Rule: a page's `parent:` must match its folder (CI-linted).
3. Open a PR — CI builds the site and checks every link.
