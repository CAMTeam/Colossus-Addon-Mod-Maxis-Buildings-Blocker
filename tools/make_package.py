#!/usr/bin/env python3
"""Assemble the release folder of Colossus Addon Mod - Maxis Buildings Blocker.

    python tools/make_package.py                  # -> release-package/Colossus Addon Mod - Maxis Buildings Blocker (V 4.0.0)/
    python tools/make_package.py -o out
    python tools/make_package.py --names          # print folder/archive names (key=value) and exit

The release folder holds the 900-overrides folder built by tools/build_dat.py and the files
in package/, copied unchanged. The version comes from the VERSION file (MAJOR.MINOR.PATCH)
and is used in full, so 1.0.0 gives "(V 1.0.0)" and "..._V_1.0.0.zip".

Requires Python 3.8+ and no third-party modules.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(-[0-9A-Za-z.]+)?$")


def read_version():
    with open(os.path.join(REPO, "VERSION"), encoding="ascii") as fh:
        version = fh.read().strip()
    if not VERSION_RE.match(version):
        sys.exit(f"error: VERSION must look like 1.0.0 or 1.0.0-rc.1, not {version!r}")
    return version


def names(version):
    return {
        "version": version,
        "folder": f"Colossus Addon Mod - Maxis Buildings Blocker (V {version})",
        "archive": f"Colossus_Addon_Mod_-_Maxis_Buildings_Blocker_V_{version}.zip",
    }


def main():
    ap = argparse.ArgumentParser(description="Assemble the release folder.")
    ap.add_argument("-o", "--output", default=os.path.join(REPO, "release-package"),
                    help="directory that receives the release folder (default: ./release-package)")
    ap.add_argument("--names", action="store_true", help="print the release names and exit")
    args = ap.parse_args()

    info = names(read_version())
    if args.names:
        for key, value in info.items():
            print(f"{key}={value}")
        return 0

    target = os.path.join(args.output, info["folder"])
    if os.path.exists(target):
        shutil.rmtree(target)
    os.makedirs(target)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, os.path.join(REPO, "tools", "build_dat.py"), "-b", tmp], check=True)
        shutil.copytree(os.path.join(tmp, "900-overrides"), os.path.join(target, "900-overrides"))
    for entry in sorted(os.listdir(os.path.join(REPO, "package"))):
        src = os.path.join(REPO, "package", entry)
        dst = os.path.join(target, entry)
        if os.path.isdir(src):
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
    print(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
