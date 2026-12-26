---
# Made by scripts/harvest-readmes.py from README.md in cendatur at main (14874ec). Change the README, not this page.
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

Cendatur turns a stack of paper into a searchable PDF with a Fujitsu ScanSnap iX500 or iX1300. Load the feeder and press **Scan** in the app or on the scanner.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-Main-dark.avif">
  <img src="/cendatur/Cendatur-Main.avif" alt="Cendatur scanning a three-page newsletter: the pages in a grid, the name read from them selected in the name field, and earlier scans in the sidebar">
</picture>

Cendatur talks directly to the scanner over USB or Wi-Fi. You don't need to install ScanSnap Home, separate drivers or background helpers.

## Scanning

Watch the pages appear as you scan. If the document takes more than one stack, load the next stack and press **Scan** again. Press **Done** to finish the PDF.

- **Paper: Auto** measures each sheet. A letter page comes out letter-sized. Close matches round to the nearest standard size, and odd sizes keep their own dimensions.
- Cendatur straightens pages, rotates them upright, whitens the paper and darkens the print. It skips blank backs. Use **Put Back** to restore them.
- Your Mac recognises the text on each page and adds an invisible text layer to the PDF. You can copy text, search with ⌘F and find the document in Spotlight.
- Apple's on-device model suggests a filename from the first few pages. The name is already selected, so just type to replace it. The pages stay on your Mac during naming.

Drag pages to reorder them, rotate them with ⌘L and ⇧⌘L, or delete them. Press ⌘Z to undo any of these edits. The Compression row shows the file size at each setting.

## Reading

Click any scan in the sidebar to read it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-Review-dark.avif">
  <img src="/cendatur/Cendatur-Review.avif" alt="A saved scan open in Cendatur's viewer, selected in the sidebar among earlier scans">
</picture>

Moving or renaming a scan in Finder keeps its place in the sidebar. Click a selected scan again to rename it. Drag it into Finder to move it, hold Option while dragging to copy it, or right-click it to reveal it in Finder.

## Books of music

Photograph an open score from above and Cendatur flattens each page: staves come out straight, bar lines upright, and notes near the binding their true width. A photo of two facing pages becomes two pages of the PDF.

- **From photos**: choose **File ▸ Import Photos of Book…** on the Mac, or **Choose Photos of Book** in the Book menu on iPhone and iPad.
- **From a camera**: choose **Photograph Book**. Use a webcam, an iPhone or a Sony camera on USB with the Mac, or the iPhone or iPad's own camera. Take each photo yourself, or let Cendatur take one whenever you've turned the page and the book is still.
- **Page size**: choose the book's size if you know it. Otherwise Cendatur assumes staves 7 mm high, which is usual.

Keep the whole page in view, in even light, with nothing covering the staves. Pages with fewer than three staves stay as photographed.

**This is new.** We've tested the flattening only on simulated photos, and haven't tried a Sony camera with Cendatur yet. Please share your results on [GitHub](https://github.com/twarge/cendatur/issues).

## Settings

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-Settings-dark.avif">
  <img src="/cendatur/Cendatur-Settings.avif" alt="Cendatur's Settings window: scan, cleanup, saving, scanner, Wi-Fi scanner and app settings">
</picture>

Use the toolbar to change paper size, sides, colour mode (colour, grayscale or black & white) and resolution (150 to 600 dpi) between stacks. You can also change these in Settings and choose where to save scans. The default folder is Cendatur in iCloud Drive.

While idle, Cendatur listens for the **Scan** button of a scanner on USB. Over Wi-Fi [you turn this on yourself](#wi-fi-iphone-and-ipad).

**Menu bar mode** hides the Dock icon. Press **Scan** on the scanner to open a small preview beside the menu bar with the scanned page and a **Done** button.

## Wi-Fi, iPhone and iPad

Once the scanner is on your network, unplug the USB cable to scan over Wi-Fi. The preview updates one page at a time instead of line by line. You can edit and save pages as usual.

<p style="text-align:center;">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-iPhone-Setup-dark.avif">
    <img src="/cendatur/Cendatur-iPhone-Setup.avif" width="30%" alt="Setting up a Wi-Fi scanner on iPhone: an iX500 found on the network, with a field below for typing an address">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-iPhone-Home-dark.avif">
    <img src="/cendatur/Cendatur-iPhone-Home.avif" width="30%" alt="Cendatur on iPhone: the iX500 ready on Wi-Fi above a list of saved scans, with a Scan button">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-iPhone-Scan-dark.avif">
    <img src="/cendatur/Cendatur-iPhone-Scan.avif" width="30%" alt="A three-page newsletter just scanned on iPhone, its pages in a grid below its name">
  </picture>
</p>

<p style="text-align:center;">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-iPad-Setup-dark.avif">
    <img src="/cendatur/Cendatur-iPad-Setup.avif" width="30%" alt="Setting up a Wi-Fi scanner on iPad: an iX500 found on the network">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-iPad-Home-dark.avif">
    <img src="/cendatur/Cendatur-iPad-Home.avif" width="30%" alt="Cendatur on iPad: the iX500 ready on Wi-Fi above a list of saved scans">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/cendatur/Cendatur-iPad-Scan-dark.avif">
    <img src="/cendatur/Cendatur-iPad-Scan.avif" width="30%" alt="The three-page newsletter just scanned on iPad, its pages in a row below its name">
  </picture>
</p>

First put the scanner on your network:

- **With a Mac**, connect the scanner over USB and choose **Put the Scanner on Wi-Fi…** in Settings. Cendatur then uses it over Wi-Fi whenever it's unplugged.
- **With WPS**, join the scanner to your network using its WPS button, then choose **Set Up a Scanner…** in the app.

You can set up and scan from an iPhone or iPad without a computer. iCloud syncs your scanner and scan settings across devices. All three platforms save to the same Cendatur folder in iCloud Drive. The iPhone and iPad app isn't on the App Store yet. You can [build it from source](https://github.com/twarge/cendatur/blob/main/docs/development.md).

- **Password.** An iX500 has one. Unless you changed it, it's the last four digits of the serial number, and Cendatur usually works it out for itself. An iX1300 may ask to register Cendatur the first time.
- **Scan button.** Turn on **Start scanning with its Scan button** in Settings to use it over Wi-Fi. Cendatur then keeps the scanner to itself while it's open, so no other device can scan.
- **Scanner not found?** Check that it's switched on and on the same network as your device, and that Cendatur is allowed under Privacy & Security ▸ Local Network in the system's settings. You can also type in its IP address.
- **Network not supported?** The scanner can't join networks that ask for a user name or use only WPA3.

**Wi-Fi testing is limited.** We've scanned one double-sided sheet on an iX500 and tested the iX1300 only in simulation. If you try Wi-Fi, please share your results on [GitHub](https://github.com/twarge/cendatur/issues).

## Shortcuts and widgets

Run *Scan a Document* from Shortcuts or Siri to scan and return the PDF. *Get Latest Scan* returns the newest PDF. The *Recent Scans* widget lists recent scans alongside a Scan button. You can also add a Scan control to Control Center or the menu bar.

## Requirements

You'll need macOS 27 or later or iOS 27 or later, and a Fujitsu ScanSnap iX500 or iX1300. Connect it to your Mac over USB or put it on the same Wi-Fi network as your device.

Cendatur also tries other ScanSnap models over USB and labels them untested. Some features or the entire scan may fail. To help diagnose problems, save a report with Help ▸ Scanner Diagnostics and share it on [GitHub](https://github.com/twarge/cendatur/issues).

## Support

Cendatur is free and open source under the Apache 2.0 licence. Source and issues live on [GitHub](https://github.com/twarge/cendatur).

We wrote the USB driver from captures of scanner traffic and the Wi-Fi driver from published protocol notes. The [protocol specification](https://github.com/twarge/cendatur/blob/main/docs/PROTOCOL.md) documents both.

Cendatur is an independent product and is not affiliated with, endorsed by, or sponsored by Fujitsu, PFU, or Ricoh.

To build Cendatur or work on it, see [docs/development.md](https://github.com/twarge/cendatur/blob/main/docs/development.md).
