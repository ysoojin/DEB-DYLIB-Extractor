#!/usr/bin/env python3
"""Extract regular DYLIB and optional PLIST files without installing a DEB."""
import argparse
import hashlib
import re
import shutil
import subprocess
import tarfile
import tempfile
import zipfile
from pathlib import Path, PurePosixPath


def extract(deb, output, include_plist=False):
    output.mkdir(parents=True, exist_ok=False)
    found = 0
    used = set()
    with tempfile.TemporaryDirectory() as tmp:
        archive = Path(tmp) / "data.tar"
        with archive.open("wb") as stream:
            subprocess.run(["dpkg-deb", "--fsys-tarfile", str(deb.resolve())],
                           stdout=stream, check=True)
        with tarfile.open(archive, "r:") as tar, zipfile.ZipFile(
            output / "extracted.zip", "w", zipfile.ZIP_DEFLATED
        ) as bundle:
            for member in tar:
                if not member.isfile():
                    continue
                path = PurePosixPath(member.name)
                if path.suffix.lower() not in ({".dylib", ".plist"} if include_plist else {".dylib"}):
                    continue
                if path.is_absolute() or ".." in path.parts or "\\" in member.name or ":" in member.name:
                    raise ValueError("Unsafe archive path: " + member.name)
                name = path.as_posix()
                if name.casefold() in used:
                    raise ValueError("Duplicate archive path: " + name)
                used.add(name.casefold())
                with tar.extractfile(member) as source, bundle.open(name, "w", force_zip64=True) as dest:
                    shutil.copyfileobj(source, dest)
                if path.suffix.lower() == ".dylib":
                    found += 1
                    safe = re.sub(r"[^A-Za-z0-9._-]", "_", path.name)[:180]
                    with tar.extractfile(member) as source, (output / f"{found:03d}-{safe}").open("wb") as dest:
                        shutil.copyfileobj(source, dest)
                print("Extracted:", name)
    if not found:
        raise ValueError("No regular .dylib files found in DEB")
    with (output / "SHA256SUMS.txt").open("w", encoding="utf-8") as checks:
        for file in sorted(output.iterdir()):
            if file.name != "SHA256SUMS.txt":
                with file.open("rb") as stream:
                    digest = hashlib.file_digest(stream, "sha256").hexdigest()
                checks.write(f"{digest}  {file.name}\n")
    print(f"Extracted {found} DYLIB file(s).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deb")
    parser.add_argument("--output", default="release")
    parser.add_argument("--include-plist", action="store_true")
    args = parser.parse_args()
    root = Path.cwd().resolve()
    deb = (root / args.deb).resolve()
    if not deb.is_relative_to(root) or not deb.is_file() or deb.suffix.lower() != ".deb":
        parser.error("Select a .deb file inside the checked-out repository")
    extract(deb, Path(args.output), args.include_plist)


if __name__ == "__main__":
    main()
