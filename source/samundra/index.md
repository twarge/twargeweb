---
# Made by scripts/harvest-readmes.py from README.md in samundra at main (7814892). Change the README, not this page.
layout: default.liquid
title: Samundra
---

# Samundra

{% include "app-icon.liquid" %}

<p style="text-align:center;">
  <a href="https://apps.apple.com/us/app/samundra/id6800133831?mt=12">
    <img class="appstore-badge" alt="Download Samundra on the App Store" src="/img/app-store-badge.svg">
  </a>
</p>

Samundra shows the live spectrum from an Ocean Optics (now Ocean Insight) HR4000 or HR4000CG spectrometer on the Mac. It talks to the instrument directly over USB, with no vendor drivers or third-party libraries, and is free and open source.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/samundra/Samundra-macOS-dark.avif">
  <img src="/samundra/Samundra-macOS.avif" alt="Samundra on macOS: a mercury-argon lamp's spectrum, its four lines marked with their wavelengths under mercury's reference lines, beside the acquisition, correction and peak settings">
</picture>

## Features

- Live spectrum tinted by wavelength, with a hover readout of wavelength and counts
- Pinch to zoom, drag or two-finger pan to scroll, double-click to reset; settings and zoom persist
- Peaks found by prominence and marked with sub-pixel wavelengths; set the sensitivity, expected width and number of peaks
- Reference lines from the NIST Atomic Spectra Database (48,000 lines, 193–1000 nm, ions I–III), filtered by element, ionization and strength
- Integration time from 3.8 ms to 10 s, scan averaging and boxcar smoothing
- Electric-dark and nonlinearity corrections from the calibration in the instrument's EEPROM
- Records whenever a spectrometer is connected; Space pauses the display
- Save (⌘S) writes a two-column CSV of wavelength and amplitude; ⌘C copies the same CSV
- Share on the local network, with an optional passcode that encrypts the link: Samundra on another Mac, or on Apple Vision Pro built from source, shows the same chart and can set the integration time and averaging

## Requirements

macOS 27 or later, and an HR4000 or HR4000CG on USB or another Mac sharing one. The Vision Pro viewer needs visionOS 27.

## Support

Samundra is licensed under Apache 2.0. Please discuss and register issues on [GitHub](https://github.com/twarge/samundra/issues). To build Samundra or work on it, see [docs/development.md](https://github.com/twarge/samundra/blob/main/docs/development.md).

Atomic line data comes from the [NIST Atomic Spectra Database](https://physics.nist.gov/asd): Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team, National Institute of Standards and Technology.

Samundra is an independent product and is not affiliated with, endorsed by, or sponsored by Ocean Insight or Ocean Optics.
