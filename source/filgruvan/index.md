---
# Made by scripts/harvest-readmes.py from README.md in filgruvan at main (126bb62). Change the README, not this page.
layout: default.liquid
title: Filgruvan
---

# Filgruvan

{% include "app-icon.liquid" %}

Filgruvan keeps a team's files on a server of your own and shows them in Finder, the Files app, a Linux folder and the browser. It is free and open source.

<picture>
  <img src="/filgruvan/Filgruvan-macOS.avif" alt="Browsing a folder's history on macOS: the project as it was three changes ago, in front of its earlier states">
</picture>

Run the server on a Mac or Linux machine and keep the encrypted files on its disk or on a NAS. People sign in with a passkey through [Pocket ID](https://pocket-id.org). On their devices the app is called *Filer*.

The apps require macOS 15, iOS 18 or iPadOS 18, or later. The Linux client runs on Ubuntu 24.04, Debian 13 and Fedora. The server runs on Ubuntu 24.04 or a Mac.

## In Finder

- Your files appear in the sidebar beside iCloud Drive and use the same File Provider framework. They download when you open them.
- Choose *Keep Downloaded* for the folders you need without a connection. Your other Macs keep them too, if they fit.
- When two people save the same file at once, Filgruvan keeps both versions.
- Document packages such as `.rtfd` sync as a whole, and so do Finder tags and the Trash.
- Connect several servers. Each is a drive of its own in Finder, under a name you can change.

<div style="max-width:480px; margin:1.5em auto;">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/filgruvan/Filgruvan-macOS-Status-dark.avif">
    <img width="480" style="filter:drop-shadow(0 2px 8px rgb(0 0 0 / 0.35));" src="/filgruvan/Filgruvan-macOS-Status.avif" alt="The status of two servers on macOS: one up to date, the other with two files on their way">
  </picture>
</div>

## History

Browse a folder as it looked before a change, much like Time Machine, and bring back one file or the whole folder. The timeline of a single file lists who changed it and when. Open or restore any version that the server still keeps.

<div style="max-width:620px; margin:1.5em auto;">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/filgruvan/Filgruvan-macOS-Timeline-dark.avif">
    <img width="620" style="filter:drop-shadow(0 2px 8px rgb(0 0 0 / 0.35));" src="/filgruvan/Filgruvan-macOS-Timeline.avif" alt="The timeline of a floor plan on macOS: who changed it and when, with a button to restore each version">
  </picture>
</div>

## Sharing

- Share any folder with people or groups, to view or to edit. It appears beside *My Files* on their devices.
- Give someone without an account a public link, with a password and an end if you like. Administrators switch public links on.
- When access ends, the files leave that person's Mac. Changes that weren't sent yet are kept for them.

<div style="max-width:440px; margin:1.5em auto;">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="/filgruvan/Filgruvan-macOS-Share-dark.avif">
    <img width="440" style="filter:drop-shadow(0 2px 8px rgb(0 0 0 / 0.35));" src="/filgruvan/Filgruvan-macOS-Share.avif" alt="Sharing a folder on macOS with two groups and a person, and a public link below them">
  </picture>
</div>

## On the web

Browse, upload, preview, share and restore files in any browser.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/filgruvan/Filgruvan-Web-dark.avif">
  <img style="filter:drop-shadow(0 2px 8px rgb(0 0 0 / 0.35));" src="/filgruvan/Filgruvan-Web.avif" alt="A project folder on the web, with the shared spaces and administration in the sidebar">
</picture>

Search as you type, by name and by what PDF, Word and text documents say.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/filgruvan/Filgruvan-Web-Search-dark.avif">
  <img style="filter:drop-shadow(0 2px 8px rgb(0 0 0 / 0.35));" src="/filgruvan/Filgruvan-Web-Search.avif" alt="A search for a word on the web, which finds the documents that contain it">
</picture>

Administrators manage people, groups, shared spaces and signed-in devices, and check storage and backups. They have to show their passkey again first. The activity list records who did what, from where and when. Other programs can read it through [an API](https://github.com/twarge/filgruvan/blob/main/docs/audit.md).

## iPad and iPhone

Your files are a location in the Files app, so other apps can open and save them there. Sharing and history are on the web.

<div style="display:flex; flex-wrap:wrap; gap:1em; justify-content:center; margin:1.5em 0;">
  <div style="flex:1 1 16em; max-width:24em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/filgruvan/Filgruvan-iPad-dark.avif">
      <img src="/filgruvan/Filgruvan-iPad.avif" alt="A project folder in the Files app on iPad">
    </picture>
  </div>
  <div style="flex:1 1 12em; max-width:16em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/filgruvan/Filgruvan-iPhone-dark.avif">
      <img src="/filgruvan/Filgruvan-iPhone.avif" alt="The same folder in the Files app on iPhone">
    </picture>
  </div>
  <div style="flex:1 1 12em; max-width:16em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/filgruvan/Filgruvan-iPhone-App-dark.avif">
      <img src="/filgruvan/Filgruvan-iPhone-App.avif" alt="The app on iPhone: a server that is up to date, and a button to open it in Files">
    </picture>
  </div>
</div>

On a Mac, iPhone or iPad, Siri and Shortcuts can find a file by name, open it and copy its link.

## Linux

A small service keeps full copies of your files in `~/Filer`, with or without a desktop. There are `.deb` and `.rpm` packages. After installing one, run `filer sign-in files.example.com`. It is new, so keep a copy of important files elsewhere for now.

## Security

- Each file is encrypted with its own AES-256 key before it reaches the disk or NAS. The master key stays on the server.
- The server can read the files, to show previews and serve browsers. Encryption isn't end to end.
- Connections use TLS 1.3. The cryptography comes from the operating system, whose FIPS 140-3 validation depends on its version. See [encryption and FIPS coverage](https://github.com/twarge/filgruvan/blob/main/docs/encryption.md).

## Set up

1. [Set up a server](https://github.com/twarge/filgruvan/blob/main/docs/install.md#set-up-a-server) and Pocket ID, on [AWS](https://github.com/twarge/filgruvan/blob/main/deploy/aws/README.md), on [one rented server](https://github.com/twarge/filgruvan/blob/main/deploy/digitalocean/README.md) or on a machine of your own.
2. Build the app with Xcode for [a Mac](https://github.com/twarge/filgruvan/blob/main/docs/install.md#set-up-a-mac) or [an iPhone or iPad](https://github.com/twarge/filgruvan/blob/main/docs/install.md#set-up-an-iphone-or-ipad). It isn't in the App Store yet.
3. Install the client on [Linux computers](https://github.com/twarge/filgruvan/blob/main/docs/install.md#set-up-a-linux-computer).

To look around first, run `make dev` on a Mac with Rust. It starts a server with made-up people.

[The handbook](https://github.com/twarge/filgruvan/blob/main/docs/guide.md) explains everyday use, [the feature pages](https://github.com/twarge/filgruvan/blob/main/docs/features.md) every setting and limit, and [the operations guide](https://github.com/twarge/filgruvan/blob/main/docs/operations.md) backups, updates and recovery.

## Not there yet

- Databases, Git repositories, photo libraries and virtual machines: keep them outside, as a partial copy could be damaged. [More limits](https://github.com/twarge/filgruvan/blob/main/docs/features.md#limitations)
- Sharing and history in the iPhone and iPad app, and notifications while it is closed
- Downloading on demand and choosing folders on Linux
- A second server that takes over when the first one fails

## Support

Filgruvan is licensed under Apache 2.0. Report bugs and discuss issues on [GitHub](https://github.com/twarge/filgruvan/issues). To build Filgruvan or work on it, see [docs/development.md](https://github.com/twarge/filgruvan/blob/main/docs/development.md).
