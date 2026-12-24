#!/usr/bin/env python3
"""Builds each app's page from the README.md in the app's own repository.

    scripts/harvest-readmes.py [app ...] [--ref REF] [--repos DIR] [--clone URL]
                               [--dry-run | --to-build]

Each app's README.md (or readme.md) is its page on twarge.com. For every app in
source/_data/readmes.yml, this script reads README.md and the files it uses
from the app's repository at a git ref, and writes source/<slug>/index.md:

- front matter (the layout, and the title from the README's `# Title`), and
  the app-icon include after that heading;
- each screenshot, `docs/screenshots/X.avif` in an `src`, `srcset` or Markdown
  link, copied to source/<slug>/X.avif and pointed at there, so a <picture>
  keeps its dark <source>;
- absolute twarge.com links made root-relative again;
- each `<!-- site: docs/site/<name>.html -->` line replaced by that file, for
  site-only HTML, CSS and JavaScript that GitHub would strip.

The README convention is the reverse of this. The repository is the app's
`repo` in readmes.yml, or its slug, looked up in the folder that holds
twargeweb's own checkout (or in --repos). The ref is `--ref` if given,
otherwise the app's `ref`, otherwise `main`. The script reads committed files
only (never a working tree), and it never writes to an app's repository. With
--clone, a repository that is not in that folder is first cloned into it from
URL/<repo>, without its history: that is how the site's workflow on GitHub
(.github/workflows/publish.yml) has them.

An app can also ship files built from its repository, as Calcium ships its
WebAssembly demo. In readmes.yml, `files` maps paths in the repository to
paths in source/<slug>/, and `build`, if there is one, is a shell command that
makes them first. A built folder can be named whole, with a slash after it and
after where it goes (`./` for source/<slug>/ itself). The command runs in an
export of the repository at the same commit (git archive, so no checkout is
touched) in a cache folder (--cache), where cargo's target/ folder is kept
between builds. What it made is kept there too, in <slug>.files, and it is not
run again while the commit and the entry in readmes.yml are the same. --dry-run
does not build, and --to-build says only which apps would be built.

Screenshots in source/<slug>/ that the new page no longer uses are deleted;
the app icons (icon.avif, icon-dark.avif) and anything that is not an AVIF are
left alone. Nothing is written for an app whose README cannot be converted:
the reason is printed, the other apps go ahead, and the exit status is 1.
--dry-run says what would change and writes nothing.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCREENSHOTS = "docs/screenshots/"
ICONS = {"icon.avif", "icon-dark.avif"}


class HarvestError(Exception):
    pass


# --- source/_data/readmes.yml -----------------------------------------------

KEYS = {"slug": str, "repo": str, "ref": str, "build": str, "files": dict}


def scalar(value, where: str) -> str:
    value = (value or "").strip()
    if value and value[0] in "\"'":
        if len(value) < 2 or value[-1] != value[0]:
            raise HarvestError(f"{where}: unbalanced quotes")
        return value[1:-1]
    return re.sub(r"\s+#.*$", "", value)


def read_apps(path: Path) -> list:
    """Reads readmes.yml: a YAML list of maps whose values are one-line strings
    or, for a key with nothing after its colon, one level of `key: value` lines
    indented under it. That is all the YAML it uses, so the script needs
    nothing beyond the standard library."""
    apps, nested, column = [], None, 0
    for number, line in enumerate(path.read_text().splitlines(), 1):
        where = f"{path}:{number}"
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if nested is not None and len(line) - len(line.lstrip(" ")) > column:
            match = re.match(r"^ +([^\s#\"'][^:]*?): +(\S.*)$", line)
            if not match:
                raise HarvestError(f"{where}: not a `key: value` line: {line!r}")
            nested[match.group(1)] = scalar(match.group(2), where)
            continue
        nested = None
        match = re.match(r"^(- +| +)([A-Za-z_][\w-]*):(?: +(.*))?$", line)
        if not match or (match.group(1).startswith(" ")
                         and (not apps or len(match.group(1)) != column)):
            raise HarvestError(f"{where}: not the list this script reads: {line!r}")
        if match.group(1).startswith("-"):
            apps.append({})
            column = len(match.group(1))
        key, value = match.group(2), scalar(match.group(3), where)
        if key not in KEYS:
            raise HarvestError(f"{where}: unknown key {key!r} (known: {', '.join(KEYS)})")
        if (KEYS[key] is dict) != (not value):
            raise HarvestError(f"{where}: {key} takes "
                               + ("indented lines of `key: value`" if KEYS[key] is dict else "a value"))
        apps[-1][key] = nested = {} if KEYS[key] is dict else None
        if value:
            apps[-1][key] = value
    for app in apps:
        if "slug" not in app:
            raise HarvestError(f"{path}: every app needs a slug")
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

    def readme(self) -> str:
        """The name of the repository's README, which may be in lowercase."""
        names = self._git("ls-tree", "--name-only", self.commit).stdout.decode().splitlines()
        found = [name for name in names if name.lower() == "readme.md"]
        if not found:
            raise HarvestError("there is no README.md")
        return found[0]

    def export(self, folder: Path):
        """Writes the commit's files into folder, emptied first but for its
        target/ folder, where cargo keeps what it has built."""
        folder.mkdir(parents=True, exist_ok=True)
        for item in folder.iterdir():
            if item.name == "target":
                continue
            if item.is_dir() and not item.is_symlink():
                shutil.rmtree(item)
            else:
                item.unlink()
        archive = subprocess.Popen(["git", "-C", str(self.repo), "archive", self.commit],
                                   stdout=subprocess.PIPE)
        tar = subprocess.run(["tar", "-x", "-f", "-", "-C", str(folder)],
                             stdin=archive.stdout, capture_output=True)
        archive.stdout.close()
        if archive.wait() or tar.returncode:
            raise HarvestError(f"could not export {self.repo.name} at {self.commit[:7]}: "
                               + tar.stderr.decode().strip())


# --- Files built from the repository -------------------------------------------

def check_target(target: str, slug: str):
    if (not re.fullmatch(r"(?:[\w-][\w.-]*/)*[\w-][\w.-]*", target)
            or target == "index.md" or target in ICONS):
        raise HarvestError(f"files: {target!r} is not a path this script may write in "
                           f"source/{slug}/")


def files_below(folder: Path) -> dict:
    """The files in a folder and the folders in it, by their paths there."""
    return {path.relative_to(folder).as_posix(): path
            for path in sorted(folder.rglob("*")) if path.is_file()}


def build_record(app: dict, snapshot: Snapshot) -> str:
    """What a build was made from: while this is the same, so is the build."""
    return f"{snapshot.commit}\n{app['build']}\n{json.dumps(app['files'])}\n"


def is_built(app: dict, snapshot: Snapshot, cache: Path) -> bool:
    stamp = cache / f"{app['slug']}.built"
    return (stamp.exists() and stamp.read_text() == build_record(app, snapshot)
            and (cache / f"{app['slug']}.files").is_dir())


def build(app: dict, snapshot: Snapshot, cache: Path) -> None:
    """Builds the app's `files` and keeps them in the cache, in <slug>.files."""
    folder, kept, stamp = (cache / f"{app['slug']}{end}" for end in ("", ".files", ".built"))
    if stamp.exists():
        stamp.unlink()
    snapshot.export(folder)
    print(f"{app['slug']}: building {snapshot.repo.name} at {snapshot.commit[:7]}: "
          f"{app['build']}", file=sys.stderr, flush=True)
    result = subprocess.run(["/bin/sh", "-c", app["build"]], cwd=folder, stdout=sys.stderr,
                            env=dict(os.environ, CARGO_TARGET_DIR=str(folder / "target")))
    if result.returncode:
        raise HarvestError(f"the build failed (exit status {result.returncode})")
    made = {}
    for source, target in app["files"].items():
        if source.endswith("/"):
            below = files_below(folder / source)
            if not below:
                raise HarvestError(f"files: {source} has nothing in it after the build")
            made.update({("" if target == "./" else target) + name: path
                         for name, path in below.items()})
        elif (folder / source).is_file():
            made[target] = folder / source
        else:
            raise HarvestError(f"files: {source} is not there after the build")
    if kept.exists():
        shutil.rmtree(kept)
    for target, path in made.items():
        check_target(target, app["slug"])
        (kept / target).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, kept / target)
    stamp.write_text(build_record(app, snapshot))


def built_files(app: dict, snapshot: Snapshot, cache: Path, dry_run: bool) -> tuple:
    """Returns the app's `files` ({path in source/<slug>/: bytes}, or None on a
    dry run that would build) and lines for the report."""
    files = app.get("files") or {}
    for source, target in files.items():
        if source.endswith("/") != target.endswith("/") or (source.endswith("/") and "build" not in app):
            raise HarvestError(f"files: {source}: {target}: only a folder that is built can be "
                               "named whole, with a slash after both")
        if target != "./":
            check_target(target.rstrip("/"), app["slug"])
    if not files:
        return {}, []
    if "build" not in app:
        try:
            return {target: snapshot.read(source) for source, target in files.items()}, []
        except FileNotFoundError as missing:
            raise HarvestError(f"files: {missing} is not in the repository")
    if is_built(app, snapshot, cache):
        done = f"built before from {snapshot.commit[:7]}"
    elif dry_run:
        return None, [f"would build at {snapshot.commit[:7]}: {app['build']}"]
    else:
        started = time.monotonic()
        build(app, snapshot, cache)
        done = f"built from {snapshot.commit[:7]} in {time.monotonic() - started:.0f} s"
    output = {name: path.read_bytes()
              for name, path in files_below(cache / f"{app['slug']}.files").items()}
    return output, [f"{done}: {len(output)} files, {sum(map(len, output.values())):,} bytes"]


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
            f"# Made by scripts/harvest-readmes.py from {snapshot.readme()} in {snapshot.repo.name} at "
            f"{snapshot.ref} ({snapshot.commit[:7]}). Change the README, not this page.\n"
            "layout: default.liquid\n"
            f"title: {yaml_string(title)}\n"
            "---\n\n")


# --- One app -----------------------------------------------------------------

def snapshot_of(app: dict, repos: Path, clone_from, ref_override) -> Snapshot:
    """The app's repository at its ref, cloned first if there is no copy and
    `clone_from` says where from."""
    name, ref = app.get("repo", app["slug"]), ref_override or app.get("ref") or "main"
    if clone_from and not (repos / name).exists():
        result = subprocess.run(["git", "clone", "--quiet", "--depth", "1", "--no-checkout",
                                 "--branch", ref, f"{clone_from.rstrip('/')}/{name}",
                                 str(repos / name)], capture_output=True, text=True,
                                env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
        if result.returncode:
            raise HarvestError(f"could not clone {name} at {ref}: {result.stderr.strip()}")
    return Snapshot(repos / name, ref)


def harvest(app: dict, snapshot: Snapshot, source: Path, cache: Path, dry_run: bool) -> list:
    slug = app["slug"]
    readme = snapshot.read(snapshot.readme()).decode()
    page, screenshots, title = convert(readme, slug, lambda p: snapshot.read(p).decode())
    page = front_matter(title, snapshot) + page

    files = {}
    for name in screenshots:
        try:
            files[name] = snapshot.read(SCREENSHOTS + name)
        except FileNotFoundError:
            raise HarvestError(f"the README uses {SCREENSHOTS}{name}, which is missing")
    built, report = built_files(app, snapshot, cache, dry_run)
    clash = set(built or {}) & set(files)
    if clash:
        raise HarvestError(f"files: {', '.join(sorted(clash))} is also a screenshot")
    files.update(built or {})

    folder = source / slug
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
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
    if folder.exists():
        for stale in sorted(folder.glob("*.avif")):
            if stale.name not in files and stale.name not in ICONS:
                report.append(f"{'would delete' if dry_run else 'deleted'} {stale.name}, "
                              "which the page no longer uses")
                if not dry_run:
                    stale.unlink()
    return [f"{slug}: {snapshot.readme()} at {snapshot.ref} ({snapshot.commit[:7]}), "
            f"{len(screenshots)} screenshots"] + ["  " + line for line in report]


def default_cache() -> Path:
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Caches" / "twargeweb-harvest"
    return Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "twargeweb-harvest"


def default_repos() -> Path:
    """The folder that holds twargeweb's main checkout, even from a worktree."""
    common = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--git-common-dir"],
                            capture_output=True, text=True, check=True).stdout.strip()
    return (ROOT / common).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("apps", nargs="*", metavar="app",
                        help="slugs to harvest (default: every app in readmes.yml)")
    parser.add_argument("--ref", help="the git ref to read in every repository, "
                        "instead of each app's `ref` in readmes.yml or main")
    parser.add_argument("--repos", type=Path, help="the folder holding the app repositories "
                        "(default: the one holding twargeweb)")
    parser.add_argument("--clone", metavar="URL", help="where to clone a repository from that "
                        "is not in that folder: URL/<repo>")
    parser.add_argument("--source", type=Path, default=ROOT / "source",
                        help="the site's source folder (default: source/)")
    parser.add_argument("--cache", type=Path, default=default_cache(),
                        help="where apps with a `build` are exported and built "
                        "(default: %(default)s)")
    only = parser.add_mutually_exclusive_group()
    only.add_argument("--dry-run", action="store_true",
                      help="say what would change; build and write nothing")
    only.add_argument("--to-build", action="store_true",
                      help="print the slugs of the apps that would be built, and nothing else")
    args = parser.parse_args()

    try:
        apps = read_apps(args.source / "_data" / "readmes.yml")
    except (HarvestError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    unknown = set(args.apps) - {app["slug"] for app in apps}
    if unknown:
        print(f"error: not in readmes.yml: {', '.join(sorted(unknown))}",
              file=sys.stderr)
        return 1
    repos = (args.repos or default_repos()).expanduser().resolve()

    cache = args.cache.expanduser()
    failed = False
    for app in apps:
        if args.apps and app["slug"] not in args.apps:
            continue
        try:
            snapshot = snapshot_of(app, repos, args.clone, args.ref)
            if args.to_build:
                if "build" in app and "files" in app and not is_built(app, snapshot, cache):
                    print(app["slug"], flush=True)
                continue
            print("\n".join(harvest(app, snapshot, args.source, cache, args.dry_run)), flush=True)
        except HarvestError as error:
            failed = True
            print(f"{app['slug']}: not harvested: {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
