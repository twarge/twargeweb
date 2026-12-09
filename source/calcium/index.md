---
# Made by scripts/harvest-readmes.py from README.md in calcium at main (aaf4171). Change the README, not this page.
layout: default.liquid
title: Calcium
---

# Calcium

{% include "app-icon.liquid" %}

<p style="text-align:center;">
  <a href="https://apps.apple.com/us/app/calcium-text-calculator/id6795935652?mt=12">
    <img class="appstore-badge" alt="Download Calcium on the App Store" src="/img/app-store-badge.svg">
  </a>
</p>

<style>
  @font-face {
    font-family: "Fira Code";
    font-style: normal;
    font-weight: 400;
    font-display: swap;
    src: url("/fonts/firacode/FiraCode-Regular.woff2") format("woff2");
  }
  @font-face {
    font-family: "Fira Code";
    font-style: normal;
    font-weight: 700;
    font-display: swap;
    src: url("/fonts/firacode/FiraCode-Bold.woff2") format("woff2");
  }

  /* A Mac window, faked: the demo sits in it live. */
  .calcium-window {
    max-width: 720px;
    margin: 2em auto;
    border-radius: 12px;
    background: #ffffff;
    box-shadow: 0 22px 70px rgba(0, 0, 0, 0.22), 0 0 0 1px rgba(0, 0, 0, 0.08);
    overflow: hidden;
  }
  .calcium-titlebar {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 12px 14px;
    background: linear-gradient(#f6f6f6, #efefef);
    border-bottom: 1px solid rgba(0, 0, 0, 0.07);
  }
  .calcium-titlebar .dot {
    width: 12px; height: 12px; border-radius: 50%;
    box-shadow: inset 0 0 0 0.5px rgba(0, 0, 0, 0.15);
  }
  .dot-close    { background: #ff5f57; }
  .dot-minimize { background: #febc2e; }
  .dot-zoom     { background: #28c840; }
  .calcium-titlebar .doc-title {
    flex: 1;
    text-align: center;
    /* Balance the traffic lights so the title truly centres. */
    margin-right: 52px;
    font: 13px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    color: #6e6e73;
  }
  /* No internal scrolling: the backdrop flows and gives the window its
     height, the textarea overlays it exactly, and the page's own scrollbar
     does the rest. The two stay the same height because they render the same
     text and the backdrop repaints on every keystroke. */
  .calcium-frame {
    position: relative;
  }
  .calcium-frame .backdrop,
  .calcium-frame textarea {
    box-sizing: border-box;
    margin: 0;
    border: none;
    padding: 22px 26px;
    font: 14px/1.5 "Fira Code", ui-monospace, SFMono-Regular, Menlo, monospace;
    font-variant-ligatures: contextual;
    white-space: pre-wrap;
    word-wrap: break-word;
    background: transparent;
  }
  /* The backdrop paints above the textarea, pointer-transparent, so its
     anchors are clickable; the caret draws beneath and shows through. */
  .calcium-frame .backdrop {
    color: #1d1d1f;
    pointer-events: none;
    min-height: 8em;
    position: relative;
    z-index: 1;
  }
  .calcium-frame .backdrop a { color: #0f6bd8; pointer-events: auto; }
  .calcium-frame .backdrop .dim { color: #86868b; opacity: 0.7; }
  .calcium-frame textarea {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    color: transparent;
    caret-color: #1d1d1f;
    outline: none;
    resize: none;
    z-index: 0;
  }
  .calcium-frame .prose   { color: #86868b; }
  .calcium-frame .raw     { color: #86868b; }
  .calcium-frame .heading { font-weight: 700; }
  .calcium-frame .comment { color: #61788f; }
  .calcium-frame .answer  { color: #86868b; }
  .calcium-frame .error   { color: #d0342c; }
  .calcium-frame .redef {
    text-decoration: underline wavy #e58900 1px;
    text-underline-offset: 3px;
  }
  .calcium-frame .tok-num { color: #0f6bd8; }
  .calcium-frame .tok-str { color: #8a5a00; }
  .calcium-frame .tok-kw  { color: #8a3fc9; }
  .calcium-frame .tok-fn  { color: #d63384; }
  .calcium-frame .tok-def { color: #0e8377; }
  .calcium-frame .tok-dir { color: #8a3fc9; }
  .calcium-frame .tok-op  { color: #86868b; }
  .calcium-frame .loading {
    position: absolute; inset: 0; display: grid; place-items: center;
    color: #86868b; font: 13px ui-monospace, monospace;
  }

  /* The same window as the Mac draws it in dark mode. */
  @media (prefers-color-scheme: dark) {
    .calcium-window {
      background: #1e1e1e;
      box-shadow: 0 22px 70px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(255, 255, 255, 0.1);
    }
    .calcium-titlebar {
      background: linear-gradient(#333333, #2b2b2b);
      border-bottom-color: rgba(0, 0, 0, 0.6);
    }
    .calcium-titlebar .doc-title { color: #a1a1a6; }
    .calcium-frame .backdrop { color: #e5e5e7; }
    .calcium-frame .backdrop a { color: #4da3ff; }
    .calcium-frame .backdrop .dim { color: #8e8e93; }
    .calcium-frame textarea { caret-color: #e5e5e7; }
    .calcium-frame .prose,
    .calcium-frame .raw,
    .calcium-frame .answer,
    .calcium-frame .tok-op,
    .calcium-frame .loading { color: #98989d; }
    .calcium-frame .comment { color: #8fa6bd; }
    .calcium-frame .error   { color: #ff6961; }
    .calcium-frame .tok-num { color: #4da3ff; }
    .calcium-frame .tok-str { color: #e0b15a; }
    .calcium-frame .tok-kw,
    .calcium-frame .tok-dir { color: #c38bff; }
    .calcium-frame .tok-fn  { color: #ff6fb0; }
    .calcium-frame .tok-def { color: #3fc9b8; }
  }
</style>

<div class="calcium-window">
  <div class="calcium-titlebar">
    <span class="dot dot-close"></span>
    <span class="dot dot-minimize"></span>
    <span class="dot dot-zoom"></span>
    <span class="doc-title">Calcium Demo.calcium — Edit me!</span>
  </div>
  <div class="calcium-frame">
    <div class="backdrop" id="backdrop"></div>
    <textarea id="editor" spellcheck="false" autocapitalize="off"
              autocomplete="off" autocorrect="off"></textarea>
    <div class="loading" id="loading">loading the engine…</div>
  </div>
</div>

<script type="module" src="/{{page.file.parent}}/calcium.js"></script>

- **Answers live in the text.** End a line with `=>` and the answer is written in after it as you type, and saved with the file. A document is plain Markdown, readable anywhere; Calcium opens Calca's `.calca` files too.
- **Units are arithmetic.** Convert with `in` (`100 ft in m`), define your own (`Helen = 1000 ships`), and let unknown ones cancel.
- **Exact numbers and algebra.** Rationals rather than floating point, symbolic simplification, complex numbers, equations solved for an unknown, and `±` uncertainty carried through.
- **Plots** draw under their own line: `plot(sin(t), 0..2pi)`.
- **Prose is Markdown,** with headings, emphasis and links. Completions show each name's current value, and on iPhone, calculator keys sit above the keyboard.
- **On the Mac:** export to Typst, or typeset a PDF with [Typeset](/typeset/); Compute Calcium in any app's Services menu; Quick Look previews; option-drag a number to scrub it.
- **Everywhere:** Shortcuts actions to evaluate text or convert it to Typst, and `mass of earth = #?` asks Apple Intelligence for the value, on device.

<div style="display:flex; flex-wrap:wrap; gap:1em; justify-content:center; align-items:flex-start; margin:1.5em 0;">
  <div style="flex:1 1 20em; max-width:30em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/calcium/Calcium-macOS-dark.avif">
      <img src="/calcium/Calcium-macOS.avif" alt="Calcium on macOS: unit conversions, each answer written in after its arrow">
    </picture>
  </div>
  <div style="flex:1 1 13em; max-width:20em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/calcium/Calcium-Preferences-dark.avif">
      <img src="/calcium/Calcium-Preferences.avif" alt="Calcium's Settings window on macOS">
    </picture>
  </div>
</div>

<div style="display:flex; flex-wrap:wrap; gap:1em; justify-content:center; align-items:flex-start; margin:1.5em 0;">
  <div style="flex:1 1 12em; max-width:16em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/calcium/Calcium-iPhone-dark.avif">
      <img src="/calcium/Calcium-iPhone.avif" alt="The same document on iPhone">
    </picture>
  </div>
  <div style="flex:1 1 12em; max-width:16em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/calcium/Calcium-iPhone-Prefs-dark.avif">
      <img src="/calcium/Calcium-iPhone-Prefs.avif" alt="Calcium's settings on iPhone, over the document">
    </picture>
  </div>
</div>

<div style="display:flex; flex-wrap:wrap; gap:1em; justify-content:center; align-items:flex-start; margin:1.5em 0;">
  <div style="flex:1 1 16em; max-width:24em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/calcium/Calcium-iPad-dark.avif">
      <img src="/calcium/Calcium-iPad.avif" alt="The same document on iPad">
    </picture>
  </div>
  <div style="flex:1 1 16em; max-width:24em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/calcium/Calcium-iPad-Prefs-dark.avif">
      <img src="/calcium/Calcium-iPad-Prefs.avif" alt="Calcium's settings on iPad, with the colour palette">
    </picture>
  </div>
</div>

Calcium needs macOS 27, or iOS and iPadOS 27, or later. The same engine also runs as a command-line tool, [`calcium`](https://github.com/twarge/calcium/tree/main/crates/calcium-cli), and in a [GTK editor for Linux](https://github.com/twarge/calcium/tree/main/apps/gtk).

To build Calcium or work on it, see [docs/development.md](https://github.com/twarge/calcium/blob/main/docs/development.md).
