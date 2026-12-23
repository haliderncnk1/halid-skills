"""Build or verify the portable skill, or restore its individual modules. Standard library only."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

REPO = Path(__file__).resolve().parents[1]
NAME = "halid-skills"
SKILL = REPO / "skills" / NAME
BUNDLE = REPO / "dist" / (NAME + ".skill")


def require(condition, reason):
    if not condition:
        raise SystemExit(reason)


def inventory():
    manifest = json.loads((SKILL / "references/sources.json").read_bytes())
    modules = manifest["modules"]
    names = [m["id"] for m in modules]
    require(names and len(set(names)) == len(names), "Missing or repeated module")
    require(all(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", n) for n in names), "Invalid module name")
    main = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    require(main.startswith("---\nname: " + NAME + "\n") and "\ndescription: " in main, "Invalid skill header")
    entries = {}
    for path in sorted(SKILL.rglob("*")):
        require(not path.is_symlink(), "Symlink inside skill: " + str(path))
        rel = path.relative_to(SKILL)
        if "__pycache__" in rel.parts or path.suffix in {".pyc", ".pyo"} or path.name == ".DS_Store":
            continue
        if path.is_dir():
            continue
        require(path.is_file() and "\\" not in str(rel), "Invalid path: " + str(rel))
        allowed = rel.as_posix() in {"SKILL.md", "agents/openai.yaml", "references/sources.json"}
        allowed |= len(rel.parts) >= 3 and rel.parts[0] == "references" and rel.parts[1] in names
        require(allowed, "Unlisted file: " + str(rel))
        require(path.name.lower() != "skill.md" or str(rel) == "SKILL.md", "Nested SKILL.md")
        entries[rel.as_posix()] = path
    require(len({k.casefold() for k in entries}) == len(entries), "Case collision")
    for m in modules:
        prefix = "references/" + m["id"] + "/"
        require(m["entry"] == prefix + "PLAYBOOK.md" and m["entry"] in entries, "Missing playbook")
        require("(" + m["entry"] + ")" in main, "Missing link to " + m["id"])
        parts = [p for k, p in entries.items() if k.startswith(prefix)]
        require(len(parts) == m["files"] and sum(p.stat().st_size for p in parts) == m["bytes"],
                "Check module manifest: " + m["id"])
        if "notice" in m:
            require(m["notice"] in entries, "Missing notice: " + m["id"])
    return entries, names


def pack(target, entries):
    target.parent.mkdir(parents=True, exist_ok=True)
    require(not target.exists(), "Choose a new output path: " + str(target))
    with ZipFile(target, "x") as archive:
        for key in sorted(entries, key=lambda s: (s != "SKILL.md", s)):
            info = ZipInfo(NAME + "/" + key, date_time=(2026, 12, 23, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, entries[key].read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)


def check(target, entries):
    with ZipFile(target) as archive:
        names = archive.namelist()
        require(sorted(names) == sorted(NAME + "/" + f for f in entries), "Archive inventory mismatch")
        for key, p in entries.items():
            path = NAME + "/" + key
            meta = archive.getinfo(path)
            require(meta.file_size == p.stat().st_size and meta.external_attr >> 16 == 0o100644,
                    "Size or file type mismatch: " + key)
            require(archive.read(path) == p.read_bytes(), "Content mismatch: " + key)
    print("OK", len(entries), "files | SHA-256", hashlib.sha256(target.read_bytes()).hexdigest())


def split(destination, entries, names):
    require(not destination.exists(), "Choose a new directory: " + str(destination))
    destination.mkdir(parents=True, exist_ok=False)
    for key, p in entries.items():
        parts = key.split("/")
        if len(parts) < 3 or parts[0] != "references":
            continue
        if len(parts) == 3 and parts[-1] == "PLAYBOOK.md":
            parts[-1] = "SKILL.md"
        out = destination.joinpath(*parts[1:])
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("xb") as fp:
            fp.write(p.read_bytes())
    print("Restored", len(names), "modules in", destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Compare the distributed skill to its source")
    mode.add_argument("--output", type=Path, help="Create a new package at an unused path")
    mode.add_argument("--split", type=Path, help="Restore individual skill folders in a new directory")
    args = parser.parse_args()
    entries, names = inventory()
    if args.split:
        split(args.split, entries, names)
        return
    target = args.output or BUNDLE
    if not args.check:
        pack(target, entries)
    check(target, entries)


if __name__ == "__main__":
    main()
