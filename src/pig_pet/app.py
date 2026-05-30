from __future__ import annotations

from pathlib import Path
import tkinter as tk

from PIL import Image, ImageTk

from .assets import SpriteManifest, load_manifest
from .controller import PetController

DEFAULT_DISPLAY_SCALE = 0.5


def scale_dimensions(size: tuple[int, int], scale: float) -> tuple[int, int]:
    width = max(1, round(size[0] * scale))
    height = max(1, round(size[1] * scale))
    return (width, height)


class PigPetWindow:
    def __init__(self, asset_root: Path, *, display_scale: float = DEFAULT_DISPLAY_SCALE) -> None:
        self.asset_root = Path(asset_root)
        self.manifest = load_manifest(self.asset_root)
        self.display_scale = display_scale
        self.display_size = scale_dimensions(self.manifest.canvas_size, self.display_scale)
        self.root = tk.Tk()
        self.root.title("Pig Pet")
        self.root.overrideredirect(True)
        self.root.wm_attributes("-topmost", True)
        self.root.wm_attributes("-transparentcolor", "white")
        self.root.configure(bg="white")

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        start_x = max(0, screen_w - self.display_size[0] - 120)
        start_y = max(0, screen_h - self.display_size[1] - 160)

        self.controller = PetController(
            manifest=self.manifest,
            start_position=(start_x, start_y),
            footprint_size=self.display_size,
        )
        self.frames = self._load_photo_frames()
        self.label = tk.Label(self.root, bg="white", bd=0, highlightthickness=0)
        self.label.pack()

        self.drag_origin: tuple[int, int] | None = None
        self.window_origin: tuple[int, int] | None = None
        self.last_tick_ms = 120

        self.root.bind("<ButtonPress-1>", self._on_press)
        self.root.bind("<B1-Motion>", self._on_drag)
        self.root.bind("<ButtonRelease-1>", self._on_release)
        self.root.bind("<Button-3>", self._on_right_click)

        self.render_current_frame()

    def _load_photo_frames(self) -> dict[str, list[ImageTk.PhotoImage]]:
        photos: dict[str, list[ImageTk.PhotoImage]] = {}
        for name, animation in self.manifest.animations.items():
            animation_frames: list[ImageTk.PhotoImage] = []
            for frame_path in animation.frames:
                image = Image.open(frame_path).convert("RGBA")
                if self.display_scale != 1.0:
                    image = image.resize(self.display_size, Image.Resampling.LANCZOS)
                animation_frames.append(ImageTk.PhotoImage(image))
            photos[name] = animation_frames
        return photos

    def render_current_frame(self) -> None:
        snapshot = self.controller.snapshot()
        image = self.frames[snapshot.animation][snapshot.frame_index]
        self.label.configure(image=image)
        self.label.image = image
        self.root.geometry(
            f"{self.display_size[0]}x{self.display_size[1]}+{snapshot.position[0]}+{snapshot.position[1]}"
        )

    def tick(self) -> None:
        screen_width = self.root.winfo_screenwidth()
        self.controller.advance(self.last_tick_ms, screen_width=screen_width)
        self.render_current_frame()
        self.root.after(self.last_tick_ms, self.tick)

    def _on_press(self, event: tk.Event) -> None:
        self.drag_origin = (event.x_root, event.y_root)
        self.window_origin = tuple(self.controller.position)
        self.controller.trigger_click_reaction()
        self.render_current_frame()

    def _on_drag(self, event: tk.Event) -> None:
        if self.drag_origin is None or self.window_origin is None:
            return
        dx = event.x_root - self.drag_origin[0]
        dy = event.y_root - self.drag_origin[1]
        self.controller.position[0] = self.window_origin[0] + dx
        self.controller.position[1] = self.window_origin[1] + dy
        self.render_current_frame()

    def _on_release(self, _event: tk.Event) -> None:
        self.drag_origin = None
        self.window_origin = None

    def _on_right_click(self, _event: tk.Event) -> None:
        self.root.destroy()

    def run(self) -> None:
        self.tick()
        self.root.mainloop()


def create_window(asset_root: Path, *, display_scale: float = DEFAULT_DISPLAY_SCALE) -> PigPetWindow:
    return PigPetWindow(asset_root, display_scale=display_scale)
