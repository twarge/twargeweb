---
# Made by scripts/harvest-readmes.py from README.md in wye at main (b496633). Change the README, not this page.
layout: default.liquid
title: Wye
---

# Wye

{% include "app-icon.liquid" %}

Wye is a free, open-source git client for Mac, iPad and iPhone. It draws a repository's history as a graph, stages and commits down to single lines, and fetches, pulls and pushes over HTTPS and SSH.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/wye/Wye-macOS-dark.avif">
  <img src="/wye/Wye-macOS.avif" alt="Wye on macOS: the history graph beside a commit and its diff">
</picture>

Wye doesn't run the `git` command. It reads and writes repositories itself, through [libgit2](https://libgit2.org), so it works in the App Store sandbox and on iPad and iPhone. It runs no hooks and never reads `~/.gitconfig` or `~/.ssh`: its settings are its own, and keys and tokens stay in the Keychain. It needs macOS 27, iPadOS 27 or iOS 27.

## History

- Each branch keeps its lane and color, and its commits sit together under the merge that brought them in. Click a merge's dot to fold them away.
- Search by message, author, hash or path, and filter by date, author or branch
- A commit's changes or whole tree, blame, a file's history, and any two commits or branches compared
- Diffs syntax colored in about twenty languages. Images side by side, swiped, or as an onion skin.
- Drag a commit onto a branch to cherry-pick it, or a branch onto another to merge or rebase. Wye asks before it acts.
- Notes, linked issue references and the reflog

## Working copy

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/wye/Wye-macOS-WorkingCopy-dark.avif">
  <img src="/wye/Wye-macOS-WorkingCopy.avif" alt="The working copy on macOS: the commit message above the changed files, and a file's unstaged changes">
</picture>

- Stage or discard a file, a hunk or selected lines, and stash all, some files or some lines
- Amend, or make a fixup aimed at an earlier commit
- The message completes file names, people and issue numbers, and Apple Intelligence can draft it from the changes, on the device
- Commit as one of several identities, signed with an SSH key if you like. Other people's SSH signatures are verified.
- Save a patch, or apply one
- Undo most actions with ⌘Z, commits, merges and discards included

## Branching

- Merge, rebase, cherry-pick, revert and reset. The merge, rebase and pull sheets say beforehand which files will conflict.
- Interactive rebase: reorder, squash, fix up, reword and drop commits, or change an older commit's message or author
- Conflicts open in a three-way view: take either side, both, or type your own
- Pin the branches you use and archive the rest. Merged and stale branches are marked.
- Submodules and worktrees

## Remotes

- Fetch, pull and push over HTTPS and SSH, with progress and a cancel button. A force push refuses if the remote moved since your last fetch.
- SSH keys, Ed25519, ECDSA or RSA (2048 bits or more), made in the app or imported
- Sign in to GitHub, GitLab, Bitbucket, Gitea or Forgejo to clone, publish, and list, read, comment on, approve, create, check out and merge pull requests
- Push a tag as you make it, or take tags along with a push
- Fetch in the background on a schedule, with a notification when new commits arrive

## iPad and iPhone

The same columns on iPad, with the same menus on a long press. On iPhone they become a stack.

<div style="display:flex; flex-wrap:wrap; gap:1em; justify-content:center; margin:1.5em 0;">
  <div style="flex:1 1 16em; max-width:24em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/wye/Wye-iPad-dark.avif">
      <img src="/wye/Wye-iPad.avif" alt="Wye on iPad: the history graph and a commit's diff">
    </picture>
  </div>
  <div style="flex:1 1 16em; max-width:24em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/wye/Wye-iPad-WorkingCopy-dark.avif">
      <img src="/wye/Wye-iPad-WorkingCopy.avif" alt="The working copy on iPad">
    </picture>
  </div>
</div>

<div style="display:flex; flex-wrap:wrap; gap:1em; justify-content:center; margin:1.5em 0;">
  <div style="flex:1 1 12em; max-width:16em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/wye/Wye-iPhone-dark.avif">
      <img src="/wye/Wye-iPhone.avif" alt="The history graph on iPhone, with branches merging into main">
    </picture>
  </div>
  <div style="flex:1 1 12em; max-width:16em;">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/wye/Wye-iPhone-Diff-dark.avif">
      <img src="/wye/Wye-iPhone-Diff.avif" alt="A file's unstaged changes on iPhone, syntax colored">
    </picture>
  </div>
</div>

Wye is also a location in the Files app. Each repository is a folder that other apps can open and edit in place, with `.git` hidden from them.

## Around the system

- **Quick open** (⇧⌘O) for a repository, branch, tag or command
- **Tabs and windows** on the Mac, with back and forward
- **Watched folders**, whose repositories join and leave the list on their own
- **Siri and Shortcuts**: pull, push, fetch, commit, check out, stash, and a repository's status
- **Widgets** for a repository and for unpushed work, and a control that fetches everything
- **Finder badges** on changed files, and a menu bar item, both off until you turn them on
- **Clone links**: share an address to Wye, or open a `wye://clone` link

## Not there yet

- Git LFS
- Signing with GPG, or verifying other people's GPG signatures
- Writing comments on the lines of a pull request
- Languages other than English

## Support

Wye is licensed under Apache 2.0. Please discuss and register issues on [GitHub](https://github.com/twarge/wye/issues). To build Wye or work on it, see [docs/development.md](https://github.com/twarge/wye/blob/main/docs/development.md).
