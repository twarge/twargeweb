---
# Made by scripts/harvest-readmes.py from README.md in sangam at main (44ea2ae). Change the README, not this page.
layout: default.liquid
title: Sangam
---

# Sangam

{% include "app-icon.liquid" %}

<p style="text-align:center;">
  <a href="https://apps.apple.com/us/app/sangam-for-jitsi/id6805890967?mt=12">
    <img class="appstore-badge" alt="Download Sangam for Jitsi on the App Store" src="/img/app-store-badge.svg">
  </a>
</p>

Sangam is a Mac, iPad, and iPhone client for [Jitsi](https://jitsi.org) meetings. It talks to a Jitsi server directly, with XMPP signaling and WebRTC media written in Swift, instead of loading the Jitsi Meet web app. The video fills the window and the controls float over it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/sangam/Sangam-macOS-dark.avif">
  <img src="/sangam/Sangam-macOS.avif" alt="Sangam on macOS: Felix Brandt speaking on the stage, the participants and their feeds in the sidebar, and captions over the video">
</picture>

Sangam is on the App Store as Sangam for Jitsi, for Mac, iPad, and iPhone.

## Joining

- Server, room, and name in one form; paste a meeting link into either field and it splits into its parts
- Recent meetings rejoin in a click, with their meeting passwords and moderator sign-ins kept in the Keychain
- A room that needs a host waits for one; a password or a moderator sign-in is asked for on the same waiting screen
- Token authentication, so `meet.jit.si` sign-ins and JaaS links work alongside self-hosted servers
- Your name, recent meetings, and transcription settings follow you between devices through iCloud

## In a meeting

- Speaker view or a grid; right-click a tile to pin it to the stage
- Tiles keep their feed's shape, and the grid sizes them as large as fits, without scrolling
- A sidebar of participants with live feeds; on the Mac, double-click one to open it in its own window
- Screen sharing: a display or a window on the Mac, the whole screen on iPhone and iPad
- Chat, reactions, raised hands, and polls, with unread counts and badges on the tiles
- Sounds for joins, leaves, reactions, and knocks
- The mute button is an input meter, filling with the level WebRTC is actually sending
- On the Mac, tap the space bar to mute or unmute, or hold it to talk
- Jitsi Meet's single-key shortcuts (M, V, D, R, C, W), off while you type in chat
- Connection indicators on each tile, from inbound RTP statistics
- Incoming video quality from 180p to 1080p, requested only for feeds shown large
- Background blur, and switching cameras without dropping the call
- A mirrored self view, unless you turn it off
- The sidebar and chat float over the video or push it aside, whichever you prefer
- Controls move into More as the window narrows

## Notes, transcription, and captions

On the Mac, Notes opens a document beside the video; on iPhone and iPad, Transcript opens it in a sheet. It holds a title, the participants, a summary with action items, your own notes, and a timestamped transcript. Apple's on-device models write it, and none of it leaves the device.

- Transcription starts as you join, or with Transcribe, in about a dozen languages
- Each participant is recognized separately, so every turn has a name: up to eight remote speakers at a time, plus you
- Settled words are editable while new speech arrives
- The title, summary, and actions keep revising as the transcript is corrected, until you edit them yourself
- Only commitments backed by a quotation become actions; still, check owners and dates before relying on them
- Audio is never written to disk, and the document stays in memory until you save or share it as Markdown
- On the Mac, hanging up leaves the document open for review, and closing or quitting asks to save or discard it
- Captions: the last line or two over the video, labeled by speaker, fading five seconds after the words were spoken and leaving out your own

## Hosting and moderation

- Lobby: knock and wait, or as a moderator admit or deny from the top of the participant list
- Turn the lobby on or off, and set or clear a meeting password
- Remote mute, and audio and video moderation where participants ask before unmuting
- Make someone a moderator, or remove them from the meeting
- Breakout rooms: create, join, and remove them, and move people between them
- Speaker stats: floor time per participant, during the meeting and after
- An invite link to copy or share

## Apple platform integration

- On iPhone and iPad the meeting is a CallKit call: call-priority audio, the system's mute control, and the Dynamic Island
- On the Mac, a menu bar item with microphone, camera, and hang-up during a meeting
- Picture in Picture
- Siri, Spotlight, and Shortcuts can join a room, toggle mute, and leave, and suggest rooms you joined recently
- `sangam:` meeting links, and Handoff between devices
- Notifications for knocks and chat messages while the app is in the background
- Noise suppression through WebRTC's audio processing; on the Mac, Sangam points you to the system's Voice Isolation mode instead

## iPad

On iPad the participants and their feeds sit beside the stage, captions run along its foot, and the controls gather in a capsule below.

<div style="max-width:30em; margin:1.5em auto;">
  <img src="/sangam/Sangam-iPad.avif" alt="Sangam on iPad: Felix Brandt speaking on the stage with a caption beneath, and the participants and their feeds beside it">
</div>

## iPhone

On iPhone the video fills the screen. The controls that fit stay in the bar, and the rest move into More, the gear at the top.

<div style="max-width:20em; margin:1.5em auto;">
  <img src="/sangam/Sangam-iPhone.avif" alt="Sangam on iPhone: Nora Quinlan pinned and filling the screen, with the controls along the bottom">
</div>

## How it is built

- One Swift package speaks Jitsi's protocols: XMPP over WebSocket, SASL and JWT authentication, MUC presence and source metadata, Jingle, and the Colibri bridge channel, over WebSocket or, where a deployment offers none, SCTP
- SSRC rewriting by default: the bridge re-points a fixed set of receive slots as the forwarded speakers change
- Outgoing video in three simulcast layers with RTX
- Native WebRTC and Metal rendering, with no WebKit, Chromium, or React Native in the meeting path
- Transcription reads decoded audio per remote track through WebRTC's native interface, and recognizes it away from the audio thread
- The same code on the Mac, iPad, and iPhone, with AppKit and UIKit supplying only the platform surfaces

## Requirements

macOS 27, or iOS and iPadOS 27, or later, and a Jitsi server to connect to. Sangam is developed against a self-hosted deployment, and other servers or older releases may not work. Transcription and captions use Apple's on-device speech models, and the generated title, summary, and actions also need Apple Intelligence. There is an Apple Vision Pro build, but it cannot join meetings until Jitsi's WebRTC supports visionOS.

To build Sangam or work on it, see [docs/development.md](https://github.com/twarge/sangam/blob/main/docs/development.md).
