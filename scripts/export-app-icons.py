#!/usr/bin/env python3
"""Export each app's icon, light and dark, as AVIF for its page under source/.

Every app keeps its icon as an Icon Composer document (AppIcon.icon) in its own
repository, a sibling of this one. Icon Composer's command-line tool, ictool,
renders the Default (light) and Dark appearances of that document, and each is
written beside the app's page:

    source/wye/icon.avif        the icon as it looks in light mode
    source/wye/icon-dark.avif   the icon as it looks in dark mode

The page shows them with a <picture> whose dark <source> is chosen by
prefers-color-scheme, so the browser picks one without any JavaScript.

ictool ships inside Xcode, so the icons are made here and committed: the site is
built on Linux, where there is no ictool.

Only the work that is actually needed runs: an icon whose AVIFs are newer than
every file in its .icon document is left alone. Pass --force to export them all
again, or name apps to export only those.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parent.parent

# Each page under source/, and its app's Icon Composer document, relative to the
# folder holding the app repositories.
ICONS = {
    "calcium": "calcium/apps/Calcium/AppIcon.icon",
    "cendatur": "cendatur/Support/AppIcon.icon",
    "dexef": "dexef/DeXeF/AppIcon.icon",
    "dimensional": "dimensional/Resources/AppIcon.icon",
    "filgruvan": "filgruvan/mac/Support/AppIcon.icon",
    "geomagnetic": "geomagnetic/Resources/AppIcon.icon",
    "highdef": "hidef/Resources/AppIcon.icon",
    "horizontal": "horizontal/App/Resources/AppIcon.icon",
    "profiler": "profiler/apps/Profiler/AppIcon.icon",
    "samundra": "samundra/apps/Samundra/AppIcon.icon",
    "sangam": "sangam/apps/Sangam/AppIcon.icon",
    "stairstep": "stairstep/App/Resources/AppIcon.icon",
    "tula": "tula/Tula/AppIcon.icon",
    "typeset": "typeset/Resources/AppIcon.icon",
    "wye": "wye/App/Resources/AppIcon.icon",
    "zephyr": "zephyr/Zephyr/AppIcon.icon",
}

# ictool rendition for each output file name.
RENDITIONS = {"icon.avif": "Default", "icon-dark.avif": "Dark"}

ICTOOL_CANDIDATES = [
    "/Applications/Xcode.app/Contents/Applications/Icon Composer.app/Contents/Executables/ictool",
    "/Applications/Icon Composer.app/Contents/Executables/ictool",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export each app's icon, light and dark, as AVIF beside its page."
    )
    parser.add_argument(
        "apps",
        nargs="*",
        help=f"Pages to export, by folder name. Defaults to all: {', '.join(ICONS)}.",
    )
    parser.add_argument(
        "--apps-root",
        type=Path,
        default=REPOSITORY.parent,
        help="Folder holding the app repositories. Defaults to this repository's parent.",
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=REPOSITORY / "source",
        help="The site's source folder. Defaults to source/.",
    )
    parser.add_argument(
        "--size",
        type=int,
        default=128,
        help="Icon size in points; it is rendered at twice this in pixels. Defaults to 128.",
    )
    parser.add_argument(
        "--quality",
        type=int,
        default=80,
        help="AVIF quality passed to ImageMagick. Defaults to 80.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Export every icon, even where the AVIFs are already up to date.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print what would be exported without writing anything.",
    )
    return parser.parse_args()


def find_tool(name: str, candidates: list[str], hint: str) -> str:
    for candidate in candidates:
        if Path(candidate).is_file():
            return candidate
    found = shutil.which(name)
    if found:
        return found
    print(f"error: {name} is required; {hint}", file=sys.stderr)
    sys.exit(1)


def newest_mtime(document: Path) -> float:
    """The latest change to the .icon document, which is a folder of files."""
    times = [document.stat().st_mtime]
    times.extend(path.stat().st_mtime for path in document.rglob("*") if path.is_file())
    return max(times)


def is_up_to_date(document: Path, outputs: list[Path]) -> bool:
    if not all(output.exists() for output in outputs):
        return False
    changed = newest_mtime(document)
    return all(output.stat().st_mtime >= changed for output in outputs)


def export(
    ictool: str,
    magick: str,
    document: Path,
    rendition: str,
    target: Path,
    size: int,
    quality: int,
) -> None:
    with tempfile.TemporaryDirectory() as scratch:
        png = Path(scratch) / "icon.png"
        subprocess.run(
            [
                ictool,
                str(document),
                "--export-image",
                "--output-file",
                str(png),
                "--platform",
                "macOS",
                "--rendition",
                rendition,
                "--width",
                str(size),
                "--height",
                str(size),
                "--scale",
                "2",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        temporary = target.with_name(f".{target.stem}.tmp.avif")
        try:
            subprocess.run(
                [magick, str(png), "-quality", str(quality), str(temporary)],
                check=True,
            )
            temporary.replace(target)
        finally:
            temporary.unlink(missing_ok=True)


def main() -> int:
    args = parse_args()

    unknown = [app for app in args.apps if app not in ICONS]
    if unknown:
        print(f"error: no icon is known for {', '.join(unknown)}", file=sys.stderr)
        return 1
    apps = args.apps or list(ICONS)

    ictool = find_tool("ictool", ICTOOL_CANDIDATES, "it comes with Xcode (Icon Composer).")
    magick = find_tool("magick", [], "install ImageMagick so `magick` is on PATH.")

    exported = skipped = missing = 0
    for app in apps:
        document = args.apps_root / ICONS[app]
        page = args.source / app
        if not document.is_dir():
            print(f"missing: {app}: no icon document at {document}", file=sys.stderr)
            missing += 1
            continue
        if not page.is_dir():
            print(f"missing: {app}: no page folder at {page}", file=sys.stderr)
            missing += 1
            continue

        outputs = [page / name for name in RENDITIONS]
        if not args.force and is_up_to_date(document, outputs):
            print(f"skip: {app} is already up to date")
            skipped += 1
            continue

        for name, rendition in RENDITIONS.items():
            target = page / name
            print(f"{'would export' if args.dry_run else 'export'}: {target} ({rendition})")
            if not args.dry_run:
                export(ictool, magick, document, rendition, target, args.size, args.quality)
        exported += 1

    verb = "to export" if args.dry_run else "exported"
    print(f"{'Dry run complete' if args.dry_run else 'Complete'}: {exported} {verb}, "
          f"{skipped} already up to date, {missing} missing.")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
