from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Animation:
    name: str
    frames: tuple[Path, ...]


@dataclass(frozen=True)
class SpriteManifest:
    asset_root: Path
    canvas_size: tuple[int, int]
    anchor: str
    animations: dict[str, Animation]


def load_manifest(asset_root: Path) -> SpriteManifest:
    manifest_path = Path(asset_root) / "manifest.json"
    raw = json.loads(manifest_path.read_text(encoding="utf-8"))
    animations: dict[str, Animation] = {}

    for name, config in raw["animations"].items():
        frames = tuple((Path(asset_root) / frame["file"]).resolve() for frame in config["frames"])
        animations[name] = Animation(name=name, frames=frames)

    return SpriteManifest(
        asset_root=Path(asset_root).resolve(),
        canvas_size=tuple(raw["canvas_size"]),
        anchor=raw["anchor"],
        animations=animations,
    )

