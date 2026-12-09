---
# Made by scripts/harvest-readmes.py from README.md in cendatur at main (cf41654). Change the README, not this page.
layout: default.liquid
title: Cendatur
---

# Cendatur

{% include "app-icon.liquid" %}

<p style="text-align:center;">
  <a href="https://apps.apple.com/us/app/id6796118741?mt=12">
    <img class="appstore-badge" alt="Download Cendatur on the App Store" src="/img/app-store-badge.svg">
  </a>
</p>

Cendatur scans paper on a Fujitsu ScanSnap iX500 or iX1300 and saves it as a PDF. Load the feeder, press Scan — in the app or on the scanner itself — and the pages land in your scans folder straightened, upright, searchable, and sized to the paper they came from.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-Main-dark.avif">
  <img src="/cendatur/Cendatur-Main.avif" alt="Cendatur scanning a three-page newsletter: the pages in a grid, the name read from them selected in the name field, and earlier scans in the sidebar">
</picture>

It needs none of the scanner's own software — no ScanSnap Home, no drivers, no helper processes. Cendatur speaks to the scanner directly over USB, so the whole thing is one small app.

## Scanning

Pages appear while the paper is still moving, so you know at once if the stack went in upside down.

- **Paper: Auto** measures each sheet: a letter page comes out letter-sized, near-standard sizes snap to the standard, odd sizes keep their own.
- **Clean pages**: straightened and turned upright, blank backs left out (**Put Back** returns them), paper whitened and print darkened.
- **Searchable**: every page is read on your Mac and its words stored invisibly in the PDF, for ⌘F, copying and Spotlight.
- **Named for you**: Apple's on-device model proposes a name from the first pages, selected so typing your own replaces it. Nothing leaves the Mac.
- **One document or many**: scan again to add pages; press **Done** to finish the PDF.

Drag pages to reorder them, turn them with ⌘L and ⇧⌘L, or delete them; ⌘Z undoes each. The Compression row shows what the file will weigh at each setting.

## Reading

Click any scan in the sidebar to read it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-Review-dark.avif">
  <img src="/cendatur/Cendatur-Review.avif" alt="A saved scan open in Cendatur's viewer, selected in the sidebar among earlier scans">
</picture>

The sidebar follows the files themselves, so a scan renamed or moved in the Finder keeps its place. Click a selected scan again to rename it, drag it out to move it (Option to copy), or right-click to reveal it in the Finder.

## Settings

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-Settings-dark.avif">
  <img src="/cendatur/Cendatur-Settings.avif" alt="Cendatur's Settings window: scan, cleanup, saving, scanner and app settings">
</picture>

Everything is here, and what changes from one stack to the next — paper size, sides, colour, grayscale or black & white, 150 to 600 dpi — is in the window's toolbar too. Scans go to Cendatur in iCloud Drive unless you choose another folder.

**The scanner's own Scan button** starts a scan without touching the Mac; Cendatur watches for it while idle.

**Menu bar mode** hides the Dock icon. A scan started from the scanner's button pops up a small preview by the menu bar, with the page and a Done button.

## Shortcuts and widgets

*Scan a Document*, in Shortcuts or from Siri, scans and hands back the PDF; *Get Latest Scan* returns the newest one. The *Recent Scans* widget lists your latest scans beside a Scan button, and a Scan control can go in Control Center or the menu bar.

## Requirements

macOS 27 or later, and a Fujitsu ScanSnap iX500 or iX1300 connected by USB. Their Wi-Fi mode uses a protocol Fujitsu never documented, so Cendatur doesn't speak it.

Other ScanSnap models are tried too, labelled untested: they may work completely, partly or not at all. Help ▸ Scanner Diagnostics saves a report of how yours responds; send it on [GitHub](https://github.com/twarge/cendatur/issues) and support may not be far off.

## Support

Cendatur is free and open source under the Apache 2.0 licence. Source and issues live on [GitHub](https://github.com/twarge/cendatur).

The driver was written from scratch by recording the scanner's USB traffic; the [protocol specification](https://github.com/twarge/cendatur/blob/main/docs/PROTOCOL.md) is in the repository too, for anyone else with a ScanSnap and an afternoon.

Cendatur is an independent product and is not affiliated with, endorsed by, or sponsored by Fujitsu, PFU, or Ricoh.

To build Cendatur or work on it, see [docs/development.md](https://github.com/twarge/cendatur/blob/main/docs/development.md).
