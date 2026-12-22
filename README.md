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
`source/<app>/index.md`. The site is published by
`.github/workflows/publish.yml`, which makes every such page afresh from the
apps' repositories on GitHub each time: on a push to `main` here, every night,
and by *Run workflow* in the Actions tab, which is how to publish a change to
an app at once. If an app's page or its build fails, nothing is published and
the site stays as it was. There is nothing to commit here for a change to an
app.

To see the pages on your own Mac, run

    scripts/harvest-readmes.py

It reads each README at the app's `ref` in readmes.yml (`main` if there is
none), from the repositories in the folder that holds this one, and writes
`source/<app>/index.md` and the screenshots the page uses. Name apps to harvest
only those; add `--ref` to read another branch everywhere, or `--dry-run` to see
what would change, and then build the site with `cobalt serve`. The copies of
the pages that are committed here are what a pull request is checked with. They
need committing again only when they have become too old for that.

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
with three scripts, and Dimensional's documentation of Cadmium is a folder of
pages with an engine of their own. The script builds in an export of the
repository at the same commit, in `~/Library/Caches/twargeweb-harvest`
(`--cache` to change), where cargo keeps its work between builds; it builds
again only for a new commit or a changed entry. `--dry-run` doesn't build.
Calcium's needs Rust and its WebAssembly target:

    rustup target add wasm32-unknown-unknown

Dimensional's needs a Mac and a Swift toolchain besides, which `Web/tools.sh`
in its repository downloads (1.7 GB, and 5 GB unpacked). Without it, that app is reported as not
harvested and the others go ahead. What it builds is not committed here.

The repositories the workflow clones must be public. GitHub stops the nightly
run of a repository that has had no commits for 60 days, and says so by email;
the Actions tab starts it again.

## License

Copyright 2026 Twarge LLC. Licensed under the Apache License, Version 2.0; see
[LICENSE](LICENSE) or https://www.apache.org/licenses/LICENSE-2.0.

Bundled third-party assets keep their own licenses: Fira Code
(`source/fonts/firacode/LICENSE-FiraCode.txt`) and Libertinus
(`source/fonts/libertinus/OFL.txt`) are both under the SIL Open Font License.
