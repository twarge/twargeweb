---
# Made by scripts/harvest-readmes.py from README.md in profiler at main (702a770). Change the README, not this page.
layout: default.liquid
title: Profiler
---

# Profiler

{% include "app-icon.liquid" %}

Profiler turns a camera into a laser beam profiler on the Mac, iPad and iPhone. It shows the live beam with its horizontal and vertical profiles, and measures ISO 11146 widths, centroid, ellipticity and angle.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/profiler/Profiler-macOS-dark.avif">
  <img src="/profiler/Profiler-macOS.avif" alt="Profiler on macOS: settings on the left, the beam and its profiles with two time series below, and the measurements on the right">
</picture>

## Features

- ISO 11146 D4σ widths (horizontal, vertical, major and minor), centroid, ellipticity and azimuth, with a Gaussian fit and FWHM for each profile
- Sources: a Sony camera over PC Remote (PTP) with ISO control, any USB video (UVC) camera, or a synthetic beam with known ground truth
- An auto-gain servo that holds the peak at a target fraction of full scale, with saturation, clipping and background reported every frame
- Dark-frame subtraction, and a noise threshold and integration aperture set per ISO 11146-1
- Time-series plots of any metric, over 10 seconds to 10 minutes
- Nine colormaps, logarithmic scale, display gain, the 1/e² ellipse and a centroid crosshair
- µm/pixel from the camera's sensor, for Sony bodies it recognises, or from a lens-free sensor's width
- Analysis of one colour channel: on a Bayer sensor, green has twice the samples of red or blue
- One window per camera, so several cameras measure at once, each with settings of its own
- Publish a window on the local network, optionally behind a passcode, to watch it from another Mac, an iPad, an iPhone or a Vision Pro
- Share or drag out the beam image as PNG, the profiles as CSV and the metrics as JSON

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/profiler/Profiler-iPad-dark.avif">
  <img src="/profiler/Profiler-iPad.avif" alt="Profiler on iPadOS: the beam and its profiles with three time series below, and the measurements beside them">
</picture>

## Requirements

macOS 27, iPadOS 27 or iOS 27, and a camera on USB: a Sony body in PC Remote or USB Streaming mode, or any UVC camera. No vendor SDK or driver is needed. Tested with a Sony α7C. On visionOS 27, Profiler shows a window published from another device, or the synthetic beam.

On the Mac, set Image Capture's *Connecting this camera opens:* to **No application** and quit Photos: PTP allows one session per camera.

## Support

Profiler is free and open source under the Apache 2.0 licence. Please discuss and register issues on [GitHub](https://github.com/twarge/profiler/issues). To build Profiler or work on it, or for camera setup, troubleshooting and how the measurement is made, see [docs/development.md](https://github.com/twarge/profiler/blob/main/docs/development.md).
