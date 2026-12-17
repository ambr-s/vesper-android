#!/usr/bin/env python3
# Copyright 2026 Vesper contributors
# SPDX-License-Identifier: AGPL-3.0-only
"""Select versioned series without changing patches for the published Signal pin."""
import re
import sys
from pathlib import Path


def patch_directory(root: Path, tag: str) -> Path:
    match = re.fullmatch(r'v([0-9]+)\.([0-9]+)\.([0-9]+)', tag)
    if match is None:
        raise ValueError(f'Invalid Signal release tag: {tag!r}')
    version = tuple(map(int, match.groups()))
    if version >= (8, 39, 0):
        return root / 'patches/signal-8.39'
    if version >= (8, 38, 0):
        return root / 'patches/signal-8.38'
    if version >= (8, 37, 0):
        return root / 'patches/signal-8.37'
    if version >= (8, 36, 0):
        return root / 'patches/signal-8.36'
    if version >= (8, 35, 0):
        return root / 'patches/signal-8.35'
    if version >= (8, 34, 0):
        return root / 'patches/signal-8.34'
    return root / ('patches/signal-8.33' if version >= (8, 33, 0) else 'patches')


if __name__ == '__main__':
    print(patch_directory(Path(sys.argv[1]), sys.argv[2]))
