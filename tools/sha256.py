#!/usr/bin/env python3
"""Create and verify SHA-256 checksum manifests using only the standard library."""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path
from typing import Iterable

CHUNK_SIZE = 1024 * 1024


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


def hash_files(paths: Iterable[str]) -> int:
    failed = False
    for name in paths:
        try:
            print(f"{sha256_file(Path(name))}  {name}")
        except OSError as exc:
            print(f"sha256: cannot read {name!r}: {exc}", file=sys.stderr)
            failed = True
    return 1 if failed else 0


def verify_manifest(manifest_name: str) -> int:
    try:
        lines = Path(manifest_name).read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        print(f"sha256: cannot read manifest {manifest_name!r}: {exc}", file=sys.stderr)
        return 2

    checked = failed = 0
    for line_number, line in enumerate(lines, start=1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if len(line) < 67 or line[64:66] not in ("  ", " *"):
            print(f"{manifest_name}:{line_number}: malformed checksum entry", file=sys.stderr)
            failed += 1
            continue

        expected, filename = line[:64].lower(), line[66:]
        if any(char not in "0123456789abcdef" for char in expected):
            print(f"{manifest_name}:{line_number}: invalid SHA-256 digest", file=sys.stderr)
            failed += 1
            continue

        try:
            actual = sha256_file(Path(filename))
        except OSError as exc:
            print(f"{filename}: FAILED ({exc})")
            failed += 1
            continue

        checked += 1
        if actual == expected:
            print(f"{filename}: OK")
        else:
            print(f"{filename}: FAILED (checksum mismatch)")
            failed += 1

    if checked == 0 and failed == 0:
        print("sha256: manifest contains no checksum entries", file=sys.stderr)
        return 2
    print(f"Checked {checked} file(s); {failed} failure(s).")
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Create or verify SHA-256 checksum manifests.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    hash_parser = subparsers.add_parser("hash", help="hash files")
    hash_parser.add_argument("files", nargs="+", help="files to hash")
    hash_parser.add_argument("-o", "--output", help="write checksums to this file")

    verify_parser = subparsers.add_parser("verify", help="verify a checksum manifest")
    verify_parser.add_argument("manifest", help="manifest file, e.g. SHA256SUMS")

    args = parser.parse_args()
    if args.command == "verify":
        return verify_manifest(args.manifest)

    if args.output:
        try:
            with Path(args.output).open("w", encoding="utf-8", newline="\n") as stream:
                old_stdout = sys.stdout
                try:
                    sys.stdout = stream
                    return hash_files(args.files)
                finally:
                    sys.stdout = old_stdout
        except OSError as exc:
            print(f"sha256: cannot write {args.output!r}: {exc}", file=sys.stderr)
            return 2
    return hash_files(args.files)


if __name__ == "__main__":
    raise SystemExit(main())
