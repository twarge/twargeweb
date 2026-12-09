#!/usr/bin/env python3
"""Builds each app's page from the README.md in the app's own repository.

    scripts/harvest-readmes.py [app ...] [--ref REF] [--repos DIR] [--dry-run]

Each app's README.md is its page on twarge.com. For every app in
source/_data/apps.yml that names a `repo`, this script reads README.md and the
files it uses from that repository at a git ref, and writes
source/<slug>/index.md:

- front matter (the layout, and the title from the README's `# Title`), and
  the app-icon include after that heading;
- each screenshot, `docs/screenshots/X.avif` in an `src`, `srcset` or Markdown
  link, copied to source/<slug>/X.avif and pointed at there, so a <picture>
  keeps its dark <source>;
- absolute twarge.com links made root-relative again;
- each `<!-- site: docs/site/<name>.html -->` line replaced by that file, for
  site-only HTML, CSS and JavaScript that GitHub would strip.

The README convention is the reverse of this. The ref is `--ref` if given,
otherwise the app's `ref` in apps.yml, otherwise `main`. Repositories are
looked up by name in the folder that holds twargeweb's own checkout, or in
--repos. The script reads committed files only (never a working tree), and it
never writes to an app's repository.

Screenshots in source/<slug>/ that the new page no longer uses are deleted;
the app icons (icon.avif, icon-dark.avif) and anything that is not an AVIF are
left alone. Nothing is written for an app whose README cannot be converted:
the reason is printed, the other apps go ahead, and the exit status is 1.
--dry-run says what would change and writes nothing.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCREENSHOTS = "docs/screenshots/"
ICONS = {"icon.avif", "icon-dark.avif"}


class HarvestError(Exception):
    pass


# --- source/_data/apps.yml --------------------------------------------------

def read_apps(path: Path) -> list:
    """Reads apps.yml, a flat YAML list of maps with one-line values: all the
    YAML it uses, so the script needs nothing beyond the standard library."""
    apps = []
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"^(- +| +)([A-Za-z_][\w-]*):(?: +(.*))?$", line)
        if not match or (match.group(1).startswith(" ") and not apps):
            raise HarvestError(f"{path}:{number}: not the flat list this script reads: {line!r}")
        value = (match.group(3) or "").strip()
        if value[:1] in "\"'":
            if len(value) < 2 or value[-1] != value[0]:
                raise HarvestError(f"{path}:{number}: unbalanced quotes: {line!r}")
            value = value[1:-1]
        else:
            value = re.sub(r"\s+#.*$", "", value)
        if match.group(1).startswith("-"):
            apps.append({})
        apps[-1][match.group(2)] = value
    return apps


# --- Reading a repository at a ref ---------------------------------------------

class Snapshot:
    """An app repository's files at one commit."""

    def __init__(self, repo: Path, ref: str):
        if not (repo / ".git").exists():
            raise HarvestError(f"{repo} is not a git repository")
        self.repo, self.ref = repo, ref
        result = self._git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
        if result.returncode:
            raise HarvestError(f"{repo.name} has no ref {ref!r}")
        self.commit = result.stdout.decode().strip()

    def _git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], capture_output=True)

    def read(self, path: str) -> bytes:
        result = self._git("cat-file", "blob", f"{self.commit}:{path}")
        if result.returncode:
            raise FileNotFoundError(path)
        return result.stdout


# --- README to page --------------------------------------------------------------

FENCE = re.compile(r"^( {0,3})(`{3,}|~{3,})[^\n]*\n.*?^\1\2[`~]*[ \t]*$", re.M | re.S)
SITE_MARKER = re.compile(r"^[ \t]*<!--\s*site:\s*(\S+?)\s*-->[ \t]*$", re.M)
TWARGE = re.compile(r"https?://(?:www\.)?twarge\.com(?=[/\"'\s)#?]|$)/?")
# Where a URL can sit: an attribute value, a Markdown link or image target, or
# a link reference definition.
ATTRIBUTE = re.compile(r"""\b(src|srcset|href)=(["'])(.*?)\2""", re.S)
MARKDOWN_TARGET = re.compile(r"(\]\(\s*<?)([^)\s>]+)")
REFERENCE = re.compile(r"^( {0,3}\[(?!\^)[^\]]+\]:[ \t]*<?)(\S+?)(>?)(?=[ \t]|$)", re.M)


def outside_code(text: str, change) -> str:
    """Applies `change` to the text between fenced code blocks only, so a code
    sample keeps its URLs as written."""
    parts, last = [], 0
    for fence in FENCE.finditer(text):
        parts += [change(text[last:fence.start()]), fence.group(0)]
        last = fence.end()
    return "".join(parts + [change(text[last:])])


def each_url(text: str, change) -> str:
    """Applies `change` to every URL in a link or image position. An srcset can
    list several images, so each of its candidates is changed on its own."""
    def attribute(match):
        name, quote, value = match.groups()
        if name == "srcset":
            value = ", ".join(
                " ".join([change(c.split()[0])] + c.split()[1:])
                for c in value.split(",") if c.strip())
        else:
            value = change(value)
        return f"{name}={quote}{value}{quote}"

    text = ATTRIBUTE.sub(attribute, text)
    text = MARKDOWN_TARGET.sub(lambda m: m.group(1) + change(m.group(2)), text)
    return REFERENCE.sub(lambda m: m.group(1) + change(m.group(2)) + m.group(3), text)


def convert(readme: str, slug: str, read_site) -> tuple:
    """Returns the page, the screenshots it uses (names in docs/screenshots/),
    and the README's title. `read_site(path)` returns a docs/site/ file's text."""
    text = readme.replace("\r\n", "\n")
    if re.search(r"\{\{|\{%", text):
        raise HarvestError("the README has Liquid in it ({{ or {%), which the site would "
                           "run: put site-only code in docs/site/")

    lines = text.lstrip("\n").split("\n")
    heading = re.match(r"^# +(.+?)(?: +#+)? *$", lines[0])
    if not heading:
        raise HarvestError(f"the README does not open with '# Title' but with {lines[0]!r}")
    title = heading.group(1)

    def inline(match):
        path = match.group(1)
        if not re.fullmatch(r"docs/site/(?:[\w.-]+/)*[\w-][\w.-]*", path) or "/../" in path:
            raise HarvestError(f"a site marker names {path!r}, which is not a file in docs/site/")
        try:
            return read_site(path).rstrip("\n")
        except FileNotFoundError:
            raise HarvestError(f"{path} is missing at this ref")

    body = outside_code("\n".join(lines[1:]), lambda part: SITE_MARKER.sub(inline, part))

    screenshots, strays = [], []

    def rewrite(url):
        bare = url[2:] if url.startswith("./") else url
        if bare.startswith(SCREENSHOTS):
            name = bare[len(SCREENSHOTS):]
            if "/" in name:
                raise HarvestError(f"{url} is in a folder inside docs/screenshots/")
            if name not in screenshots:
                screenshots.append(name)
            return f"/{slug}/{name}"
        url = TWARGE.sub("/", url)
        if url and not re.match(r"^(?:/|#|[a-zA-Z][a-zA-Z0-9+.-]*:|\{\{)", url):
            strays.append(url)
        return url

    body = outside_code(body, lambda part: each_url(part, rewrite))
    if strays:
        raise HarvestError("relative links that would not resolve on the site: "
                           + ", ".join(sorted(set(strays)))
                           + " (make them absolute GitHub URLs)")

    page = (f"# {title}\n\n"
            '{% include "app-icon.liquid" %}\n\n'
            + body.strip("\n") + "\n")
    return page, screenshots, title


def yaml_string(value: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9][\w .,()&'’-]*", value) and not value.endswith(" "):
        return value
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def front_matter(title: str, snapshot: Snapshot) -> str:
    return ("---\n"
            f"# Made by scripts/harvest-readmes.py from README.md in {snapshot.repo.name} at "
            f"{snapshot.ref} ({snapshot.commit[:7]}). Change the README, not this page.\n"
            "layout: default.liquid\n"
            f"title: {yaml_string(title)}\n"
            "---\n\n")


# --- One app -----------------------------------------------------------------

def harvest(app: dict, repos: Path, source: Path, ref_override, dry_run: bool) -> list:
    slug = app["slug"]
    snapshot = Snapshot(repos / app["repo"], ref_override or app.get("ref") or "main")
    try:
        readme = snapshot.read("README.md").decode()
    except FileNotFoundError:
        raise HarvestError("there is no README.md")

    page, screenshots, title = convert(readme, slug, lambda p: snapshot.read(p).decode())
    page = front_matter(title, snapshot) + page

    files = {}
    for name in screenshots:
        try:
            files[name] = snapshot.read(SCREENSHOTS + name)
        except FileNotFoundError:
            raise HarvestError(f"the README uses {SCREENSHOTS}{name}, which is missing")

    folder = source / slug
    report = []
    if app.get("name") and app["name"] != title:
        report.append(f"note: the README's title {title!r} is not apps.yml's name {app['name']!r}")
    index = folder / "index.md"
    if not index.exists() or index.read_text() != page:
        report.append(("would write " if dry_run else "wrote ") + str(index.relative_to(source.parent)))
        if not dry_run:
            folder.mkdir(parents=True, exist_ok=True)
            index.write_text(page)
    for name, data in files.items():
        target = folder / name
        if not target.exists() or target.read_bytes() != data:
            verb = "updated" if target.exists() else "added"
            report.append(f"{'would have ' + verb if dry_run else verb} {name}")
            if not dry_run:
                target.write_bytes(data)
    if folder.exists():
        for stale in sorted(folder.glob("*.avif")):
            if stale.name not in files and stale.name not in ICONS:
                report.append(f"{'would delete' if dry_run else 'deleted'} {stale.name}, "
                              "which the page no longer uses")
                if not dry_run:
                    stale.unlink()
    return [f"{slug}: README.md at {snapshot.ref} ({snapshot.commit[:7]}), "
            f"{len(files)} screenshots"] + ["  " + line for line in report]


def default_repos() -> Path:
    """The folder that holds twargeweb's main checkout, even from a worktree."""
    common = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--git-common-dir"],
                            capture_output=True, text=True, check=True).stdout.strip()
    return (ROOT / common).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("apps", nargs="*", metavar="app",
                        help="slugs to harvest (default: every app in apps.yml with a repo)")
    parser.add_argument("--ref", help="the git ref to read in every repository, "
                        "instead of each app's `ref` in apps.yml or main")
    parser.add_argument("--repos", type=Path, help="the folder holding the app repositories "
                        "(default: the one holding twargeweb)")
    parser.add_argument("--source", type=Path, default=ROOT / "source",
                        help="the site's source folder (default: source/)")
    parser.add_argument("--dry-run", action="store_true", help="say what would change; write nothing")
    args = parser.parse_args()

    try:
        apps = [app for app in read_apps(args.source / "_data" / "apps.yml") if app.get("repo")]
    except (HarvestError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    unknown = set(args.apps) - {app["slug"] for app in apps}
    if unknown:
        print(f"error: no app with a repo in apps.yml for: {', '.join(sorted(unknown))}",
              file=sys.stderr)
        return 1
    repos = (args.repos or default_repos()).expanduser().resolve()

    failed = False
    for app in apps:
        if args.apps and app["slug"] not in args.apps:
            continue
        try:
            print("\n".join(harvest(app, repos, args.source, args.ref, args.dry_run)))
        except HarvestError as error:
            failed = True
            print(f"{app['slug']}: not harvested: {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
