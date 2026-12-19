# USE THIS

A small, reusable GitHub template repository with a dependency-free SHA-256 utility.

## Included

- `tools/sha256.py` — create SHA-256 manifests and verify files against them.
- `Claude.md` — repository-specific instructions for Claude coding-assistant work.
- `LICENSE` — WCPULTBYNBC terms, incorporating Wayne Workman's WCPULT License v1.0 with narrow exceptions for this public template and Claude-assisted coding.

## Use as a GitHub template

1. Select **Use this template** on the GitHub repository page.
2. Create your new repository.
3. Clone it or download the source.
4. Adapt the project files for your own use, while reviewing the license before redistributing or using the contents.

## SHA-256 utility

Requires Python 3.8 or newer. It uses only the Python standard library; no packages need to be installed.

Create a manifest for one or more files:

```sh
python3 tools/sha256.py hash path/to/file another/file
```

Write the manifest to a file:

```sh
python3 tools/sha256.py hash path/to/file another/file --output SHA256SUMS
```

Verify files using a manifest:

```sh
python3 tools/sha256.py verify SHA256SUMS
```

The manifest uses the familiar SHA-256 checksum format. Paths are recorded as supplied, so run verification from the same working directory (or provide paths that resolve correctly from your current directory).

## License

This repository uses **WCPULTBYNBC**. Read [LICENSE](LICENSE) before using, copying, modifying, or distributing it. The base WCPULT License v1.0 is authored and copyrighted by Wayne Workman (2026); its canonical text is linked in the license file. The repository-specific exceptions are limited to public hosting/template use and Claude coding-assistant access.

## Contributing

Preserve all existing third-party notices and license files. Do not submit changes that modify `LICENSE` or remove license/copyright notices.
