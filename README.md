# x264 20240210 (Major v20240210)

VFX Platform 2025 compatible build package for x264.

## Package Information

- **Package Name**: x264
- **Version**: 20240210
- **Major Version**: 20240210
- **Repository**: vfxplatform-2025/x264-20240210
- **Description**: x264 H.264 encoder library - for FFmpeg

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
x264/
├── 20240210/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/x264/20240210`

## Version Strategy

This repository contains **Major Version 20240210** of x264. Different major versions are maintained in separate repositories:

- Major v20240210: `vfxplatform-2025/x264-20240210`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
