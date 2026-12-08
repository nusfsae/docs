---
title: Usage
parent: ldparser
nav_order: 2
permalink: /lts/external-tools/ldparser/usage/
---

# Usage

The [repo's](https://github.com/nusfsae/ldparser) `__main__` function
reads all `.ld` files in a directory and plots them:

```bash
python ldparser.py /path/to/some/dir
```

## Lap extraction

Optional lap extraction uses BCN markers from the matching `.ldx`
sidecar file — keep the pair together when moving logs around.
