import json
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
ASSET_ROOT = ROOT / "assets" / "pig_pet"
SOURCE_ROOT = ASSET_ROOT / "final"
FRAME_ROOT = ASSET_ROOT / "frames"
MANIFEST_PATH = ASSET_ROOT / "manifest.json"
FRAME_COUNT = 4
PADDING = 16

SHEETS = {
    "idle": "idle_sheet.png",
    "walk_left": "walk_left_sheet.png",
    "walk_right": "walk_right_sheet.png",
    "sleep": "sleep_sheet.png",
    "click_reactions": "click_reactions.png",
}


def frame_bounds(total_width: int, frame_count: int) -> list[tuple[int, int]]:
    bounds = []
    for index in range(frame_count):
        left = round(index * total_width / frame_count)
        right = round((index + 1) * total_width / frame_count)
        bounds.append((left, right))
    return bounds


def trim_to_alpha(image: Image.Image) -> tuple[Image.Image, tuple[int, int, int, int]]:
    rgba = image.convert("RGBA")
    bbox = rgba.getchannel("A").getbbox()
    if bbox is None:
        raise ValueError("frame has no visible pixels")
    return rgba.crop(bbox), bbox


def collect_frames() -> tuple[dict[str, list[dict]], tuple[int, int]]:
    grouped_frames: dict[str, list[dict]] = {}
    max_width = 0
    max_height = 0

    for animation, filename in SHEETS.items():
        source_path = SOURCE_ROOT / filename
        sheet = Image.open(source_path).convert("RGBA")
        animation_frames = []

        for frame_index, (left, right) in enumerate(frame_bounds(sheet.width, FRAME_COUNT), start=1):
            cell = sheet.crop((left, 0, right, sheet.height))
            trimmed, bbox = trim_to_alpha(cell)
            max_width = max(max_width, trimmed.width)
            max_height = max(max_height, trimmed.height)
            animation_frames.append(
                {
                    "index": frame_index,
                    "trimmed": trimmed,
                    "cell_bounds": [left, 0, right, sheet.height],
                    "trimmed_bounds": list(bbox),
                    "source_sheet": filename,
                }
            )

        grouped_frames[animation] = animation_frames

    return grouped_frames, (max_width + PADDING * 2, max_height + PADDING * 2)


def render_normalized_frames(grouped_frames: dict[str, list[dict]], canvas_size: tuple[int, int]) -> dict:
    FRAME_ROOT.mkdir(parents=True, exist_ok=True)
    manifest = {
        "canvas_size": list(canvas_size),
        "anchor": "bottom-center",
        "padding": PADDING,
        "animations": {},
    }

    for animation, frames in grouped_frames.items():
        animation_dir = FRAME_ROOT / animation
        animation_dir.mkdir(parents=True, exist_ok=True)
        manifest_frames = []

        for frame in frames:
            canvas = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
            trimmed: Image.Image = frame["trimmed"]
            paste_x = (canvas_size[0] - trimmed.width) // 2
            paste_y = canvas_size[1] - PADDING - trimmed.height
            canvas.alpha_composite(trimmed, (paste_x, paste_y))

            filename = f"{animation}_{frame['index']:02d}.png"
            output_path = animation_dir / filename
            canvas.save(output_path)

            manifest_frames.append(
                {
                    "file": output_path.relative_to(ASSET_ROOT).as_posix(),
                    "size": [canvas_size[0], canvas_size[1]],
                    "trimmed_size": [trimmed.width, trimmed.height],
                    "paste": [paste_x, paste_y],
                    "cell_bounds": frame["cell_bounds"],
                    "trimmed_bounds": frame["trimmed_bounds"],
                    "source_sheet": frame["source_sheet"],
                }
            )

        manifest["animations"][animation] = {
            "frame_count": len(manifest_frames),
            "frames": manifest_frames,
        }

    return manifest


def main() -> None:
    grouped_frames, canvas_size = collect_frames()
    manifest = render_normalized_frames(grouped_frames, canvas_size)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Wrote frames to {FRAME_ROOT}")
    print(f"Wrote manifest to {MANIFEST_PATH}")
    print(f"Canvas size: {canvas_size[0]}x{canvas_size[1]}")


if __name__ == "__main__":
    main()
