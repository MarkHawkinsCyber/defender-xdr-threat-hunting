#!/usr/bin/env python3
"""Documentation-only checks for local KQL files; NOT a KQL parser."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("// Title:", "// MITRE:", "// Required table:", "// Intent:", "// Limitations:")

def validate():
    paths = sorted((ROOT / "hunts").glob("*.kql"))
    errors = []
    if len(paths) < 8:
        errors.append(f"Expected at least 8 hunts; found {len(paths)}")
    for path in paths:
        body = path.read_text(encoding="utf-8")
        for marker in REQUIRED:
            if marker not in body:
                errors.append(f"{path.name}: missing {marker}")
        if "ago(" not in body:
            errors.append(f"{path.name}: no bounded lookback detected")
        if "| project" not in body:
            errors.append(f"{path.name}: lacks explicit projection")
    return errors

if __name__ == "__main__":
    issues = validate()
    print('\n'.join(issues) if issues else "Static hunt checks passed (not KQL execution).")
    sys.exit(bool(issues))
