# Twarge Website!

Uses Cobalt! First, install rust via rustup; follow these instructions:

    https://rustup.rs

Then install cobalt using:

    cargo install cobalt-bin --force

To run a development server, be sure the ./build directory exists (and is empty), then:

    cobalt serve

And then navigate to http://localhost:1024 to view the site. 

Convert all images to AVIF using 

    magick mogrify -format avif -quality 85% *.heic

Replace PNGs in the source tree with AVIF versions using

    scripts/replace-source-pngs-with-avif.py

Generate App Store-ready screenshots using

    scripts/prepare-app-store-screenshots.py

Export each app's icon, light and dark, for its page using

    scripts/export-app-icons.py

It runs Icon Composer's `ictool`, which comes with Xcode, on each app's
`AppIcon.icon` in the sibling app repositories, and writes
`source/<app>/icon.avif` and `source/<app>/icon-dark.avif`. A page shows them
under its title with `{% include "app-icon.liquid" %}`: a `<picture>` whose dark
source the browser picks by `prefers-color-scheme`, so no JavaScript is needed.
A new app needs a line in the script's `ICONS` table. The icons are committed,
since the site is built on Linux, where there is no `ictool`.

The site follows the system's light or dark appearance. Every color is a CSS
variable at the top of `source/style/style.css`, set once for each appearance.

All three scripts only do the work that is needed: images already converted are left
alone, and an output older than its source is regenerated. Add `--dry-run` to
see what would change, `--force` to redo everything anyway, or `--clean` to
empty the screenshot output directory first.

Device screenshots exported with white around the device edge get that white
made transparent during AVIF conversion, so they sit on the page background
rather than on a white block. Only white connected to the outside edge is
cleared, so a white document inside the device stays white. Use `--keep-white`
to leave the surround alone, or `--white-fuzz` to change how much of the
anti-aliased edge is taken (10% by default).

## App pages come from the apps' READMEs

An app's page is its repository's `README.md`. For an app listed in
`source/_data/readmes.yml`, change the README rather than
`source/<app>/index.md`, then run

    scripts/harvest-readmes.py

It reads each README at the app's `ref` in readmes.yml (`main` if there is
none), from the repositories in the folder that holds this one, and writes
`source/<app>/index.md` and the screenshots the page uses. Name apps to harvest
only those; add `--ref` to read another branch everywhere, or `--dry-run` to see
what would change. Commit what it writes: the site is built on GitHub, which
has no copy of the app repositories.

A README opens with `# <App name>` and has no front matter or Liquid: the
script adds them, and the app icon. Screenshots are in `docs/screenshots/`, as
a `<picture>` with a dark `<source>` where there is a dark version. Links to
twarge.com are absolute, so they work on GitHub, and other links into the
repository are absolute GitHub URLs. Site-only HTML, CSS or JavaScript goes in
`docs/site/<name>.html`, with a line `<!-- site: docs/site/<name>.html -->`
where it belongs. The home page, privacy and snapscan pages have no app
repository and are written here.

An app's entry can also copy files from its repository into its folder, and
build them first: Calcium's live demo is its engine compiled to WebAssembly,
with three scripts. The script builds it in an export of the repository at the
same commit, in `~/Library/Caches/twargeweb-harvest` (`--cache` to change),
where cargo keeps its work between builds; it builds again only for a new
commit. That needs Rust and its WebAssembly target:

    rustup target add wasm32-unknown-unknown

`--dry-run` doesn't build. Commit the built files with the page.

## License

Copyright 2026 Twarge LLC. Licensed under the Apache License, Version 2.0; see
[LICENSE](LICENSE) or https://www.apache.org/licenses/LICENSE-2.0.

Bundled third-party assets keep their own licenses: Fira Code
(`source/fonts/firacode/LICENSE-FiraCode.txt`) and Libertinus
(`source/fonts/libertinus/OFL.txt`) are both under the SIL Open Font License.
