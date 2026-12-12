#!/usr/bin/env python3
"""Check or raise the version everywhere.

  python3 scripts/version.py          check that all files agree
  python3 scripts/version.py 0.0.2    set a new version
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/marketplace.json"]

def slot(data):
    return data["plugins"][0] if "plugins" in data else data

def main():
    version_file = ROOT / "VERSION"
    if len(sys.argv) > 1:
        new = sys.argv[1]
        if not re.fullmatch(r"\d+\.\d+\.\d+", new):
            sys.exit("Use MAJOR.MINOR.PATCH, for example 0.0.2")
        for name in FILES:
            path = ROOT / name
            data = json.loads(path.read_text())
            slot(data)["version"] = new
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        version_file.write_text(new + "\n")
    want = version_file.read_text().strip()
    bad = [n for n in FILES if slot(json.loads((ROOT / n).read_text()))["version"] != want]
    if f"## {want}" not in (ROOT / "CHANGELOG.md").read_text():
        bad.append("CHANGELOG.md")
    if bad:
        sys.exit(f"Version {want} is missing from: {', '.join(bad)}")
    print(f"OK {want}")

main()
