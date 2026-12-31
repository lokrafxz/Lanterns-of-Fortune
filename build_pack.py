#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the two version-specific Spring Festival resource pack archives."""
from __future__ import annotations

import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source"
PACK_SOURCE = SOURCE / "pack"
GUI_OVERLAYS = SOURCE / "gui"
DIST = ROOT / "dist"

PACK_NAME = "Lanterns of Fortune"
DESCRIPTION = (
    "§cLanterns of Fortune §6· §e春灯纳福 §7| §fJava 1.19.2 / 1.20.1\n"
    "§7红灯笼 · 窗花 · 福字 · 小羊彩蛋"
)
FORMATS = {
    "1.19.2": 9,
    "1.20.1": 15,
}
# A fixed timestamp keeps rebuilds byte-for-byte reproducible.
FIXED_ZIP_TIME = (2026, 1, 1, 0, 0, 0)


def write_entry(zf: zipfile.ZipFile, name: str, data: bytes) -> None:
    info = zipfile.ZipInfo(name, date_time=FIXED_ZIP_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def zip_name(version: str) -> str:
    return f"{PACK_NAME}-{version}.zip"


def collect_files(version: str) -> dict[str, Path]:
    files: dict[str, Path] = {}
    for base in (PACK_SOURCE, GUI_OVERLAYS / version):
        if not base.is_dir():
            raise SystemExit(f"Missing source directory: {base}")
        for path in sorted(base.rglob("*")):
            if path.is_file():
                rel = path.relative_to(base).as_posix()
                files[rel] = path
    # pack.mcmeta is generated per version and must sit at the archive root.
    files.pop("pack.mcmeta", None)
    return files


def build(version: str, pack_format: int) -> Path:
    DIST.mkdir(parents=True, exist_ok=True)
    target = DIST / zip_name(version)
    files = collect_files(version)
    meta = {
        "pack": {
            "pack_format": pack_format,
            "description": DESCRIPTION,
        }
    }
    meta_bytes = json.dumps(meta, ensure_ascii=False, indent=2).encode("utf-8") + b"\n"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        write_entry(zf, "pack.mcmeta", meta_bytes)
        for rel, path in files.items():
            if rel == "pack.mcmeta":
                continue
            write_entry(zf, rel, path.read_bytes())
    return target


def main() -> None:
    # sanity: the source itself must never carry a stale pack.mcmeta
    if (PACK_SOURCE / "pack.mcmeta").exists():
        raise SystemExit("source/pack/pack.mcmeta should not exist; it is generated per version")
    for version, fmt in FORMATS.items():
        out = build(version, fmt)
        with zipfile.ZipFile(out) as zf:
            names = zf.namelist()
            if len(names) != len(set(names)):
                raise SystemExit(f"Duplicate entries in {out.name}")
        print(f"{out.name}: {out.stat().st_size:,} bytes, {len(names)} entries")


if __name__ == "__main__":
    main()
