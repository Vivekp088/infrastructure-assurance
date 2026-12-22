"""Compare a restored directory with a trusted, separately stored file manifest."""

import argparse, hashlib, json, re
from pathlib import Path


def validate_path(name):
    if (
        name != name.strip()
        or re.search(r"^[A-Za-z]:|[\\\x00-\x1f]", name)
        or any(part in ("", ".", "..") for part in name.split("/"))
    ):
        raise ValueError("Expected relative file paths with forward slashes")


def manifest_entries(pairs):
    entries = {}
    for name, digest in pairs:
        validate_path(name)
        if name in entries:
            raise ValueError("Duplicate manifest path")
        entries[name] = digest
    return entries


def scan(root):
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Expected a directory")
    result = {}

    def visit(folder):
        for p in sorted(folder.iterdir()):
            if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
                raise ValueError("Links are not supported")
            if p.is_dir():
                visit(p)
            elif p.is_file():
                name = p.relative_to(root).as_posix()
                validate_path(name)
                with p.open("rb") as f:
                    result[name] = hashlib.file_digest(
                        f, "sha256"
                    ).hexdigest()
            else:
                raise ValueError("Special files are not supported")

    visit(root)
    return result


def compare(before, after):
    return {
        "missing": sorted(before.keys() - after.keys()),
        "added": sorted(after.keys() - before.keys()),
        "changed": sorted(
            k for k in before.keys() & after.keys() if before[k] != after[k]
        ),
    }


def check(mode, root, manifest):
    if manifest.resolve().is_relative_to(root.resolve()):
        raise ValueError("Store the manifest separately")
    data = scan(root)
    if mode == "baseline":
        if not data:
            raise ValueError("Empty baseline")
        with manifest.open("x", encoding="utf8") as f:
            json.dump(data, f, indent=2)
        return {}
    original = json.loads(
        manifest.read_text(encoding="utf8"), object_pairs_hook=manifest_entries
    )
    if not isinstance(original, dict) or not original:
        raise ValueError("Invalid manifest")
    for name, digest in original.items():
        if not isinstance(digest, str) or not re.fullmatch("[a-fA-F0-9]{64}", digest):
            raise ValueError("Invalid SHA-256 digest")
        original[name] = digest.lower()
    return compare(original, data)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["baseline", "verify"])
    p.add_argument("root", type=Path)
    p.add_argument("manifest", type=Path)
    try:
        diff = check(**vars(p.parse_args()))
        print(json.dumps(diff, indent=2))
        raise SystemExit(int(any(diff.values())))
    except (OSError, ValueError) as e:
        p.error(str(e))
